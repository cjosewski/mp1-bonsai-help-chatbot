"""The generation commands: exit codes, JSON summaries and credential hygiene.

Every model and embedding response comes from a synthetic fake transport; no network.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import httpx
import pytest
from fakes import (
    FAKE_BASE_URL,
    FAKE_EMBEDDING_BASE_URL,
    FAKE_EMBEDDING_KEY,
    FAKE_KEY,
    FAKE_MODEL,
    FakeTransport,
    completion,
    grounded_quotes,
)
from fakes import embedding_response as embeddings
from test_gate import good_item
from test_generation import offered_ids

from bonsai_help import cli, generate
from bonsai_help.tracing import artifact_hashes

KEY_ENV = "BONSAI_HELP_SYNTHETIC_TEST_KEY"


def model_transport(*, broken=False) -> FakeTransport:
    """Chat completions get a distinct check-passing item; embeddings are one-hot."""
    counter = itertools.count(1)

    def handler(request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content)
        if request.url.path.endswith("/embeddings"):
            texts = body["input"]
            vectors = [
                [1.0 if i == n else 0.0 for i in range(len(texts))] for n in range(len(texts))
            ]
            return httpx.Response(200, json=embeddings(vectors))
        n = next(counter)
        if broken:
            return httpx.Response(200, json=completion("{synthetic-broken-json " + FAKE_KEY))
        output = {
            "item": good_item(n) | {"question": f"How do I add synthetic wall {n} in Bonsai?"},
            "cited_section_ids": offered_ids(body["messages"])[:1],
            "quotes": grounded_quotes(offered_ids(body["messages"])[:1]),
        }
        return httpx.Response(200, json=completion(json.dumps(output)))

    return FakeTransport(handler)


@pytest.fixture
def run_config(tmp_path, monkeypatch):
    monkeypatch.setenv(KEY_ENV, FAKE_KEY)
    path = tmp_path / "run-config.json"
    path.write_text(
        json.dumps(
            {
                "base_url": FAKE_BASE_URL,
                "model": FAKE_MODEL,
                "embedding_model": "synthetic-embedding",
                "seed": 7,
                "artifact_root": str(tmp_path / "runs"),
                "api_key_env": KEY_ENV,
            }
        )
    )
    return path


def invoke(capsys, argv, transport=None):
    code = cli.main(argv, transport=(transport or model_transport()).transport)
    out, err = capsys.readouterr()
    for key in (FAKE_KEY, FAKE_EMBEDDING_KEY):
        assert key not in out and key not in err
    assert "Traceback" not in err
    return code, out, err


def test_cli_exit_codes(tmp_path, run_config, capsys):
    config, root = str(run_config), str(tmp_path / "runs")
    code, out, _ = invoke(capsys, ["generate", "--config", config, "--run-id", "r1"])
    assert code == 0 and json.loads(out)["status"] == "complete"
    code, out, _ = invoke(capsys, ["gate", "--config", config, "--run-id", "r1"])
    assert code == 0 and json.loads(out)["distribution"]["passed"] is True
    # A second gate is refused: evidence is written once (check failed, 1).
    code, _, err = invoke(capsys, ["gate", "--config", config, "--run-id", "r1"])
    assert code == 1 and err.startswith("error:")
    # The same run ID again is a usage error (2), not an overwrite.
    code, _, err = invoke(capsys, ["generate", "--config", config, "--run-id", "r1"])
    assert code == 2 and "new" in err
    code, _, _ = invoke(capsys, ["generate", "--config", config, "--run-id", "r2", "--count", "7"])
    assert code == 2

    # Generation exhaustion is a controlled failure (3) with its evidence kept.
    code, out, _ = invoke(
        capsys, ["generate", "--config", config, "--run-id", "r3"], model_transport(broken=True)
    )
    assert code == 3 and json.loads(out)["status"] == "incomplete"
    assert (tmp_path / "runs/r3/attempts.jsonl").read_text().count("\n") == 15

    # Collection out of batches (3); status not ready (1).
    args = ["--collection-id", "c1", "--batch-count", "5", "--max-batches", "1"]
    code, out, _ = invoke(capsys, ["collect", "--config", config, *args])
    assert code == 3 and json.loads(out)["status"] == "incomplete"
    status = ["collection-status", "--collection-id", "c1", "--artifact-root", root]
    code, out, _ = invoke(capsys, status)
    assert code == 1 and json.loads(out)["status"] == "incomplete"
    freeze = ["cohort", "--collection-id", "c1", "--cohort-id", "k1", "--artifact-root", root]
    code, _, err = invoke(capsys, freeze)
    assert code == 1 and "not ready" in err

    # A ready collection freezes into a cohort (0) that verifies (0).
    args = ["--collection-id", "c2", "--batch-count", "50", "--max-batches", "1"]
    code, out, _ = invoke(capsys, ["collect", "--config", config, *args])
    assert code == 0 and json.loads(out)["status"] == "ready"
    freeze = ["cohort", "--collection-id", "c2", "--cohort-id", "k2", "--artifact-root", root]
    code, out, _ = invoke(capsys, freeze)
    assert code == 0 and len(json.loads(out)["item_ids"]) == 50
    code, out, _ = invoke(capsys, ["cohort-status", "--cohort-id", "k2", "--artifact-root", root])
    assert code == 0 and json.loads(out)["cohort_id"] == "k2"
    code, _, _ = invoke(capsys, ["cohort-status", "--cohort-id", "nope", "--artifact-root", root])
    assert code == 1

    # A leftover writer lock is evidence to inspect (1), and it is left in place.
    lock = tmp_path / "runs/r3/.generation.lock"
    lock.write_text("synthetic leftover")
    code, _, err = invoke(capsys, ["gate", "--config", config, "--run-id", "r3"])
    assert code == 1 and "lock" in err and lock.exists()


def test_cli_config_errors_exit_2(tmp_path, run_config, capsys):
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps({"base_url": "https://example.com/v1", "model": "m"}))
    for path in (bad, tmp_path / "missing.json"):
        for command in (["generate", "--run-id", "r"], ["gate", "--run-id", "r"]):
            code, _, err = invoke(capsys, [command[0], "--config", str(path), *command[1:]])
            assert code == 2 and err.startswith("error:")
    code, _, _ = invoke(capsys, ["collect", "--config", str(bad), "--collection-id", "c"])
    assert code == 2
    inside = ["collection-status", "--collection-id", "c", "--artifact-root", "src"]
    code, _, _ = invoke(capsys, inside)
    assert code == 2
    with pytest.raises(SystemExit) as raised:
        cli.main(["generate", "--run-id", "r"])
    assert raised.value.code == 2
    capsys.readouterr()


def leaky(request: httpx.Request) -> httpx.Response:
    # A hostile endpoint echoes the credential in every failure it returns.
    return httpx.Response(401, json={"error": {"message": f"bad key {FAKE_KEY}"}})


def leaky_embeddings() -> FakeTransport:
    """Chat completions as in `model_transport`; every embedding request is a leaky 401."""
    good = model_transport()

    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path.endswith("/embeddings"):
            return leaky(request)
        return good._handler(request)

    return FakeTransport(handler)


def embedding_requests(transport: FakeTransport) -> int:
    return sum(call.url.path.endswith("/embeddings") for call in transport.calls)


def test_cli_never_prints_credentials(tmp_path, run_config, monkeypatch, capsys, caplog):
    config = str(run_config)
    gate_leak = FakeTransport(leaky)
    collect_leak = leaky_embeddings()
    paths = [
        (["generate", "--config", config, "--run-id", "x1"], FakeTransport(leaky)),
        (["generate", "--config", config, "--run-id", "x2"], model_transport()),
        (["gate", "--config", config, "--run-id", "x2"], gate_leak),
        (["gate", "--config", config, "--run-id", "absent"], None),
        (
            [
                "collect",
                "--config",
                config,
                "--collection-id",
                "c",
                "--batch-count",
                "5",
                "--max-batches",
                "1",
            ],
            FakeTransport(leaky),
        ),
        (
            [
                "collect",
                "--config",
                config,
                "--collection-id",
                "c-embed",
                "--batch-count",
                "5",
                "--max-batches",
                "1",
            ],
            collect_leak,
        ),
        (
            [
                "generate",
                "--config",
                config,
                "--run-id",
                "x3",
                "--fixtures-dir",
                str(tmp_path / "no-fixtures"),
            ],
            None,
        ),
        (["generate", "--config", config, "--run-id", "../escape"], None),
    ]
    results = [invoke(capsys, argv, transport) for argv, transport in paths]
    # exhaustion 3, complete 0, embedding failed 1, no run 1, collection out of batches 3,
    # embedding failed inside collect 1, fixture slice does not verify 1, escaping ID 2.
    assert [code for code, _, _ in results] == [3, 0, 1, 1, 3, 1, 1, 2]
    for code, _, err in results:
        # Failures are one stderr line: no library log output beside the error.
        assert len(err.splitlines()) <= 1
        assert err == "" or err.startswith("error:")
    # Both embedding failures reached the key-echoing endpoint, and wrote no gate report.
    assert embedding_requests(gate_leak) >= 1 and embedding_requests(collect_leak) >= 1
    for (_, _, err), run in ((results[2], "x2"), (results[5], "c-embed-b01")):
        assert err.startswith("error: embedding failed") and "[REDACTED]" in err
        assert not (tmp_path / "runs" / run / "gate-report.json").exists()
    # The instructor library logs each failed call; the CLI keeps it quiet (the attempt
    # ledger is the record), so a terminal shows only the error line.
    assert not [r for r in caplog.records if r.name.startswith("instructor")]
    # A missing key and an unreadable key file are config errors (2).
    monkeypatch.delenv(KEY_ENV)
    code, _, err = invoke(capsys, ["generate", "--config", config, "--run-id", "x4"])
    assert code == 2 and "API key" in err
    by_file = json.loads(run_config.read_text())
    by_file["api_key_env"] = None  # exactly one credential source: the (missing) key file
    by_file["api_key_file"] = str(tmp_path / "no-such-key-file")
    keyfile_config = tmp_path / "keyfile-config.json"
    keyfile_config.write_text(json.dumps(by_file))
    code, _, err = invoke(capsys, ["generate", "--config", str(keyfile_config), "--run-id", "x5"])
    assert code == 2 and "API-key file" in err
    assert not (tmp_path / "runs/x4").exists() and not (tmp_path / "runs/x5").exists()
    attempts = Path(tmp_path / "runs/x1/attempts.jsonl").read_text()
    assert FAKE_KEY not in attempts


def test_cli_invalid_saved_record_is_evidence_not_config(tmp_path, run_config, capsys):
    config = str(run_config)
    code, _, _ = invoke(capsys, ["generate", "--config", config, "--run-id", "r1"])
    assert code == 0
    run = tmp_path / "runs/r1"
    lines = (run / "items.jsonl").read_text().splitlines()
    record = json.loads(lines[0])
    record["item"]["steps"] = ["one"]  # fails the payload schema (three steps or more)
    lines[0] = json.dumps(record)
    (run / "items.jsonl").write_text("\n".join(lines) + "\n")
    # Synthetic tampering that refreshes the ledger hashes, so only the schema catches it.
    manifest = json.loads((run / "manifest.json").read_text())
    manifest["artifacts_sha256"] = artifact_hashes(run)
    (run / "manifest.json").write_text(json.dumps(manifest))
    code, _, err = invoke(capsys, ["gate", "--config", config, "--run-id", "r1"])
    assert code == 1 and err.startswith("error:")
    assert "run config" not in err and "item.steps" in err and "inspect" in err
    assert not (run / "gate-report.json").exists()


def test_cli_interrupt_exits_130_and_keeps_the_evidence(tmp_path, run_config, capsys):
    config = str(run_config)
    good = model_transport()
    chats = itertools.count(1)

    def handler(request: httpx.Request) -> httpx.Response:
        if next(chats) == 3:
            raise KeyboardInterrupt  # synthetic Ctrl-C during the third request
        return good._handler(request)

    code, out, err = invoke(
        capsys, ["generate", "--config", config, "--run-id", "r1"], FakeTransport(handler)
    )
    assert code == 130 and out == ""
    assert err.startswith("error: interrupted") and "--resume" in err
    assert len(err.splitlines()) == 1
    run = tmp_path / "runs/r1"
    assert json.loads((run / "manifest.json").read_text())["status"] == "interrupted"
    starts = (run / "starts.jsonl").read_text().splitlines()
    assert len(starts) == 3 and (run / "attempts.jsonl").read_text().count("\n") == 2
    code, out, _ = invoke(capsys, ["generate", "--config", config, "--run-id", "r1", "--resume"])
    assert code == 0 and json.loads(out)["status"] == "complete"
    # The interrupted request stays disclosed as an unknown outcome.
    assert json.loads(out)["metrics"]["unknown_outcomes"] == 1


def test_cli_malformed_batch_slot_is_one_error_line(tmp_path, run_config, capsys):
    root = str(tmp_path / "runs")
    args = ["--collection-id", "c1", "--batch-count", "5", "--max-batches", "1"]
    code, _, _ = invoke(capsys, ["collect", "--config", str(run_config), *args])
    assert code == 3
    path = tmp_path / "runs/c1-b01/manifest.json"
    run = json.loads(path.read_text())
    run["slots"][0]["extra"] = "synthetic"  # a plain edit: the run manifest is not sealed
    path.write_text(json.dumps(run))
    status = ["collection-status", "--collection-id", "c1", "--artifact-root", root]
    code, out, err = invoke(capsys, status)
    assert code == 1 and out == ""
    assert err.startswith("error: c1-b01: batch slot plan is malformed")
    assert len(err.splitlines()) == 1


def test_cli_interrupt_with_a_failed_checkpoint_shows_the_note(
    tmp_path, run_config, capsys, monkeypatch
):
    real_checkpoint = generate.write_checkpoint

    def failing_checkpoint(path, record):
        if record.get("status") == "interrupted":
            # Synthetic failure whose text carries the key and a line break.
            raise OSError(f"synthetic disk full\nkey {FAKE_KEY}")
        real_checkpoint(path, record)

    monkeypatch.setattr(generate, "write_checkpoint", failing_checkpoint)
    good = model_transport()
    chats = itertools.count(1)

    def handler(request: httpx.Request) -> httpx.Response:
        if next(chats) == 2:
            raise KeyboardInterrupt  # synthetic Ctrl-C during the second request
        return good._handler(request)

    code, out, err = invoke(
        capsys,
        ["generate", "--config", str(run_config), "--run-id", "r1"],
        FakeTransport(handler),
    )
    assert code == 130 and out == ""
    assert err.startswith("error: interrupted") and len(err.splitlines()) == 1
    assert "interrupted checkpoint also failed" in err and "synthetic disk full" in err
    assert "[REDACTED]" in err and "inspection" in err
    assert "--resume" not in err  # resume may refuse a run whose checkpoint failed
    manifest = json.loads((tmp_path / "runs/r1/manifest.json").read_text())
    assert manifest["status"] == "running"


def test_cli_error_line_carries_the_exception_notes(run_config, capsys, monkeypatch):
    def failing_run(*args, **kwargs):
        error = ValueError("synthetic refusal")
        error.add_note(f"synthetic note\nwith key {FAKE_KEY}")
        raise error

    monkeypatch.setattr(generate, "generate_run", failing_run)
    code, out, err = invoke(capsys, ["generate", "--config", str(run_config), "--run-id", "r1"])
    assert code == 2 and out == ""
    assert err == "error: synthetic refusal; synthetic note with key [REDACTED]\n"


EMBED_KEY_ENV = "BONSAI_HELP_SYNTHETIC_EMBED_KEY"


@pytest.fixture
def split_config(tmp_path, run_config, monkeypatch):
    """The run config with a separate embedding server and its own credential."""
    monkeypatch.setenv(EMBED_KEY_ENV, FAKE_EMBEDDING_KEY)
    values = json.loads(run_config.read_text()) | {
        "embedding_base_url": FAKE_EMBEDDING_BASE_URL,
        "embedding_api_key_env": EMBED_KEY_ENV,
    }
    path = tmp_path / "split-config.json"
    path.write_text(json.dumps(values))
    return path


def split_transport(*, leak=False) -> FakeTransport:
    """Answers by path only, so a request sent to the wrong server is still recorded."""
    good = model_transport()

    def handler(request: httpx.Request) -> httpx.Response:
        if leak and request.url.path.endswith("/embeddings"):
            message = f"bad key {FAKE_EMBEDDING_KEY}"
            return httpx.Response(401, json={"error": {"message": message}})
        return good._handler(request)

    return FakeTransport(handler)


def assert_routed(transport: FakeTransport) -> None:
    """Chat requests go to base_url with the chat key; embeddings to the embedding server."""
    chats = [c for c in transport.calls if not c.url.path.endswith("/embeddings")]
    embeds = [c for c in transport.calls if c.url.path.endswith("/embeddings")]
    assert chats or embeds
    for call in chats:
        assert str(call.url) == f"{FAKE_BASE_URL}/chat/completions"
        assert call.headers["authorization"] == f"Bearer {FAKE_KEY}"
    for call in embeds:
        assert str(call.url) == f"{FAKE_EMBEDDING_BASE_URL}/embeddings"
        assert call.headers["authorization"] == f"Bearer {FAKE_EMBEDDING_KEY}"


def stored_text(root: Path) -> str:
    return "\n".join(p.read_text() for p in sorted(root.rglob("*")) if p.is_file())


def test_cli_separate_embedding_server_gets_only_embeddings(tmp_path, split_config, capsys):
    config, root = str(split_config), tmp_path / "runs"
    generation = split_transport()
    code, _, _ = invoke(capsys, ["generate", "--config", config, "--run-id", "r1"], generation)
    assert code == 0 and embedding_requests(generation) == 0
    assert_routed(generation)
    gating = split_transport()
    code, out, _ = invoke(capsys, ["gate", "--config", config, "--run-id", "r1"], gating)
    assert code == 0 and embedding_requests(gating) == 1 == len(gating.calls)
    assert_routed(gating)
    assert json.loads(out)["embedding_base_url"] == FAKE_EMBEDDING_BASE_URL
    settings = json.loads((root / "r1/manifest.json").read_text())["settings"]
    assert settings["base_url"] == FAKE_BASE_URL
    assert settings["embedding_base_url"] == FAKE_EMBEDDING_BASE_URL
    assert settings["embedding_authentication"] == "environment"

    collecting = split_transport()
    args = ["--collection-id", "c1", "--batch-count", "5", "--max-batches", "1"]
    code, _, _ = invoke(capsys, ["collect", "--config", config, *args], collecting)
    assert code == 3 and embedding_requests(collecting) >= 1
    assert_routed(collecting)
    report = json.loads((root / "c1-b01/gate-report.json").read_text())
    assert report["embedding_base_url"] == FAKE_EMBEDDING_BASE_URL
    # No saved file holds either key or the embedding key's variable name.
    text = stored_text(root)
    assert FAKE_KEY not in text and FAKE_EMBEDDING_KEY not in text and EMBED_KEY_ENV not in text


def test_cli_redacts_an_echoed_embedding_key(tmp_path, split_config, capsys, caplog):
    config = str(split_config)
    code, _, _ = invoke(capsys, ["generate", "--config", config, "--run-id", "r1"])
    assert code == 0
    leaking = split_transport(leak=True)
    code, _, err = invoke(capsys, ["gate", "--config", config, "--run-id", "r1"], leaking)
    assert code == 1 and err.startswith("error: embedding failed") and "[REDACTED]" in err
    assert embedding_requests(leaking) == 1
    assert_routed(leaking)
    assert not (tmp_path / "runs/r1/gate-report.json").exists()
    args = ["--collection-id", "c1", "--batch-count", "5", "--max-batches", "1"]
    leaking = split_transport(leak=True)
    code, _, err = invoke(capsys, ["collect", "--config", config, *args], leaking)
    assert code == 1 and "[REDACTED]" in err and embedding_requests(leaking) == 1
    for record in caplog.records:
        assert FAKE_EMBEDDING_KEY not in record.getMessage()
    assert FAKE_EMBEDDING_KEY not in stored_text(tmp_path / "runs")


def test_cli_missing_embedding_key_is_a_config_error(tmp_path, split_config, capsys, monkeypatch):
    config = str(split_config)
    code, _, _ = invoke(capsys, ["generate", "--config", config, "--run-id", "r1"])
    assert code == 0  # generation needs only the chat credential
    monkeypatch.delenv(EMBED_KEY_ENV)
    nothing = FakeTransport(lambda request: pytest.fail("no request expected"))
    code, _, err = invoke(capsys, ["gate", "--config", config, "--run-id", "r1"], nothing)
    assert code == 2 and "embedding API key" in err
    assert not (tmp_path / "runs/r1/gate-report.json").exists()
    args = ["--collection-id", "c1", "--batch-count", "5", "--max-batches", "1"]
    code, _, err = invoke(capsys, ["collect", "--config", config, *args], nothing)
    assert code == 2 and "embedding API key" in err
    assert not (tmp_path / "runs/collections").exists() and not nothing.calls


def test_cli_collect_resume_refuses_a_changed_embedding_endpoint(
    tmp_path, run_config, split_config, capsys
):
    args = ["--collection-id", "c1", "--batch-count", "5", "--max-batches", "2"]
    with_split = split_transport()
    calls = itertools.count(1)

    def interrupting(request: httpx.Request) -> httpx.Response:
        if next(calls) == 3:
            raise KeyboardInterrupt  # synthetic Ctrl-C during the third request
        return with_split._handler(request)

    code, _, _ = invoke(
        capsys, ["collect", "--config", str(split_config), *args], FakeTransport(interrupting)
    )
    assert code == 130
    before = stored_text(tmp_path / "runs")
    # The same collection with the default (chat) embedding endpoint is refused unchanged.
    other = model_transport()
    code, _, err = invoke(
        capsys, ["collect", "--config", str(run_config), *args, "--resume"], other
    )
    assert code == 2 and "identical" in err and not other.calls
    assert stored_text(tmp_path / "runs") == before
    code, out, _ = invoke(
        capsys, ["collect", "--config", str(split_config), *args, "--resume"], split_transport()
    )
    assert code == 3 and json.loads(out)["batches"][0]["status"] == "complete"


def chat_and_embedding_bodies(transport: FakeTransport) -> tuple[list[dict], list[dict]]:
    pairs = [(c.url.path.endswith("/embeddings"), json.loads(c.content)) for c in transport.calls]
    return [b for embed, b in pairs if not embed], [b for embed, b in pairs if embed]


@pytest.mark.parametrize("enabled", [None, False, True])
def test_cli_thinking_setting_reaches_chat_requests_only(tmp_path, run_config, capsys, enabled):
    values = json.loads(run_config.read_text())
    if enabled is not None:
        values["enable_thinking"] = enabled
    run_config.write_text(json.dumps(values))
    config, root = str(run_config), tmp_path / "runs"
    generation = model_transport()
    code, _, _ = invoke(capsys, ["generate", "--config", config, "--run-id", "r1"], generation)
    assert code == 0
    gating = model_transport()
    code, _, _ = invoke(capsys, ["gate", "--config", config, "--run-id", "r1"], gating)
    assert code == 0
    collecting = model_transport()
    args = ["--collection-id", "c1", "--batch-count", "5", "--max-batches", "1"]
    code, _, _ = invoke(capsys, ["collect", "--config", config, *args], collecting)
    assert code == 3

    chats, embeds = [], []
    for transport in (generation, gating, collecting):
        chat, embed = chat_and_embedding_bodies(transport)
        chats += chat
        embeds += embed
    assert chats and embeds
    for body in chats:
        if enabled is None:
            assert "chat_template_kwargs" not in body
        else:
            assert body["chat_template_kwargs"] == {"enable_thinking": enabled}
    for body in embeds:
        assert "chat_template_kwargs" not in body and "enable_thinking" not in json.dumps(body)
    settings = json.loads((root / "r1/manifest.json").read_text())["settings"]
    assert settings["enable_thinking"] is enabled


def test_cli_resume_refuses_a_changed_thinking_setting(tmp_path, run_config, capsys):
    calls = itertools.count(1)
    good = model_transport()

    def interrupting(request: httpx.Request) -> httpx.Response:
        if next(calls) == 2:
            raise KeyboardInterrupt  # synthetic Ctrl-C during the second request
        return good._handler(request)

    config = str(run_config)
    argv = ["generate", "--config", config, "--run-id", "r1"]
    code, _, _ = invoke(capsys, argv, FakeTransport(interrupting))
    assert code == 130
    before = stored_text(tmp_path / "runs")
    run_config.write_text(
        json.dumps(json.loads(run_config.read_text()) | {"enable_thinking": False})
    )
    other = model_transport()
    code, _, err = invoke(capsys, [*argv, "--resume"], other)
    assert code == 2 and "original settings" in err and not other.calls
    assert stored_text(tmp_path / "runs") == before


# The authorized hosted path (hosted diagnostic, Chad, November 28, 2026).


HOSTED_EMBED_ENV = "BONSAI_HELP_SYNTHETIC_HOSTED_EMBED_KEY"


@pytest.fixture
def hosted_env(tmp_path, monkeypatch):
    """The hosted runs root moves to the test's tmp_path; both keys are synthetic."""
    from bonsai_help import config as config_module

    monkeypatch.setattr(config_module, "HOSTED_ARTIFACT_ROOT", tmp_path / "runs")
    monkeypatch.setenv(KEY_ENV, FAKE_KEY)
    monkeypatch.setenv(HOSTED_EMBED_ENV, FAKE_EMBEDDING_KEY)


def hosted_config(tmp_path, **overrides):
    from bonsai_help import config as config_module

    path = tmp_path / "hosted-config.json"
    values = {
        "hosted": True,
        "base_url": "https://openrouter.ai/api/v1",
        "model": "openai/gpt-6-luna",
        "embedding_model": "synthetic-embedding",
        "embedding_base_url": "http://127.0.0.1:8081/v1",
        "embedding_api_key_env": HOSTED_EMBED_ENV,
        "seed": 7,
        "artifact_root": str(tmp_path / "runs"),
        "api_key_env": KEY_ENV,
        "temperature": None,
        "reasoning_effort": "medium",
        "hosted_authorization": config_module.HOSTED_AUTHORIZATION,
        "cost_cap_usd": 1.0,
        "total_cost_cap_usd": 2.0,
        "price_input_usd_per_mtok": 0.10,
        "price_output_usd_per_mtok": 0.50,
    } | overrides
    path.write_text(json.dumps(values))
    return str(path)


def test_cli_hosted_run_reserves_and_settles_in_the_spend_ledger(tmp_path, hosted_env, capsys):
    fake = model_transport()
    code, out, _ = invoke(
        capsys, ["generate", "--config", hosted_config(tmp_path), "--run-id", "h1"], fake
    )
    assert code == 0 and json.loads(out)["status"] == "complete"
    chats = [c for c in fake.calls if c.url.path.endswith("/chat/completions")]
    assert {c.url.host for c in chats} == {"openrouter.ai"}
    assert all(c.url.host == "127.0.0.1" for c in fake.calls if c not in chats)
    body = json.loads(chats[0].content)
    assert "temperature" not in body and body["reasoning"] == {"effort": "medium"}
    events = (tmp_path / "runs/hosted-spend/h1.jsonl").read_text().splitlines()
    assert len(events) == 2 * len(chats)
    assert FAKE_KEY not in "".join(events)


def test_cli_hosted_cap_exits_4_before_any_request(tmp_path, hosted_env, capsys):
    fake = model_transport()
    config = hosted_config(tmp_path, cost_cap_usd=0.0001, total_cost_cap_usd=0.0001)
    code, out, err = invoke(capsys, ["generate", "--config", config, "--run-id", "h2"], fake)
    assert code == 4 and out == ""
    assert err.startswith("error: hosted cost cap") and "nothing was sent" in err
    assert not [c for c in fake.calls if c.url.path.endswith("/chat/completions")]
    run = tmp_path / "runs/h2"
    assert (run / "starts.jsonl").read_text() == ""
    assert json.loads((run / "manifest.json").read_text())["status"] == "interrupted"


def test_cli_hosted_without_key_variable_exits_2(tmp_path, hosted_env, monkeypatch, capsys):
    monkeypatch.delenv(KEY_ENV, raising=False)
    fake = model_transport()
    code, _, err = invoke(
        capsys, ["generate", "--config", hosted_config(tmp_path), "--run-id", "h3"], fake
    )
    assert code == 2 and "API key" in err
    assert not fake.calls
    assert not (tmp_path / "runs/hosted-spend").exists()


def test_cli_hosted_gate_sends_the_embedding_key_not_the_hosted_key(tmp_path, hosted_env, capsys):
    config = hosted_config(tmp_path)
    assert invoke(capsys, ["generate", "--config", config, "--run-id", "h4"])[0] == 0
    fake = model_transport()
    invoke(capsys, ["gate", "--config", config, "--run-id", "h4"], fake)
    embeds = [c for c in fake.calls if c.url.path.endswith("/embeddings")]
    assert embeds and all(FAKE_KEY not in c.headers.get("authorization", "") for c in embeds)
    assert all(FAKE_EMBEDDING_KEY in c.headers["authorization"] for c in embeds)


def test_cli_hosted_embedding_key_equal_to_the_hosted_key_is_refused(
    tmp_path, hosted_env, monkeypatch, capsys
):
    monkeypatch.setenv(HOSTED_EMBED_ENV, FAKE_KEY)
    config = hosted_config(tmp_path)
    assert invoke(capsys, ["generate", "--config", config, "--run-id", "h5"])[0] == 0
    fake = model_transport()
    code, _, err = invoke(capsys, ["gate", "--config", config, "--run-id", "h5"], fake)
    assert code == 2 and "embedding endpoint" in err
    assert not [c for c in fake.calls if c.url.path.endswith("/embeddings")]
