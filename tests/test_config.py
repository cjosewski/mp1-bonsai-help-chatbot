import json
from pathlib import Path

import httpx
import pytest
from pydantic import ValidationError

from bonsai_help import cli
from bonsai_help import config as config_module
from bonsai_help.config import HostedRefused, RunConfig, load_config, load_prompt
from bonsai_help.doc_sources import ConfigError

REPO = Path(config_module.__file__).resolve().parents[2]
SENTINEL = "sk-sentinel-0123456789"


def make(**overrides):
    values = {
        "base_url": "http://127.0.0.1:8080/v1",
        "model": "local-model",
        "embedding_model": "local-embed",
        "seed": 7,
        "api_key_env": "BONSAI_HELP_API_KEY",
        "artifact_root": "runs",
    }
    values.update(overrides)
    return RunConfig.model_validate(values)


def test_defaults_and_example_config_load():
    config = load_config(REPO / "config" / "run.example.json")
    assert config.base_url == "http://127.0.0.1:8080/v1"
    # The example shows a separate local embedding server on another port.
    assert config.embedding_endpoint() == "http://127.0.0.1:8081/v1"
    assert config.public_settings()["embedding_authentication"] == "shared"
    assert (config.temperature, config.timeout_seconds) == (0.6, 120)
    assert (config.max_tokens, config.max_attempts, config.artifact_root) == (2000, 3, "runs")
    # The example turns a thinking model's reasoning off (Chad, November 24, 2026).
    assert config.enable_thinking is False
    assert config.public_settings()["enable_thinking"] is False


def test_selector_defaults_to_random():
    config = make()
    assert config.selector == "random-v1"
    assert config.public_settings()["selector"] == "random-v1"


def test_selector_accepts_task_v1_and_refuses_others():
    task = make(selector="task-v1")
    assert task.selector == "task-v1"
    assert task.public_settings() != make().public_settings()
    with pytest.raises(ValidationError):
        make(selector="bm25")


def test_thinking_setting_defaults_to_unset_and_is_part_of_the_identity():
    unset = make()
    assert unset.enable_thinking is None
    assert unset.public_settings()["enable_thinking"] is None
    off, on = make(enable_thinking=False), make(enable_thinking=True)
    assert (off.enable_thinking, on.enable_thinking) == (False, True)
    identities = [c.public_settings() for c in (unset, off, on)]
    assert len({json.dumps(i, sort_keys=True) for i in identities}) == 3


@pytest.mark.parametrize("value", ["false", "true", 0, 1, "no"])
def test_non_bool_thinking_setting_is_refused_at_load(tmp_path, value):
    with pytest.raises(ValidationError, match="enable_thinking"):
        make(enable_thinking=value)
    values = json.loads((REPO / "config" / "run.example.json").read_text())
    path = tmp_path / "run.json"
    path.write_text(json.dumps(values | {"enable_thinking": value}))
    with pytest.raises(ValidationError, match="enable_thinking"):
        load_config(path)


REFUSED_URLS = [
    "http://8.8.8.8/v1",
    "http://example.com/v1",
    "http://127.0.0.1:8080/api",
    "http://127.0.0.1:8080",
    "http://user:pass@127.0.0.1/v1",
    "http://127.0.0.1/v1?x=1",
    "ftp://127.0.0.1/v1",
    # Addresses Python calls "private" that are not a local model host.
    "http://[2002:808:808::1]/v1",  # 6to4 relay to 8.8.8.8
    "http://[2001::1]/v1",  # Teredo
    "http://[64:ff9b::808:808]/v1",  # NAT64 to 8.8.8.8
    "http://[::ffff:8.8.8.8]/v1",  # IPv4-mapped public address
    "http://169.254.169.254/v1",  # link-local, cloud metadata
    "http://[fe80::1]/v1",  # IPv6 link-local
    "http://192.0.2.1/v1",  # documentation range
    "http://198.18.0.1/v1",  # benchmarking range
    "http://100.64.0.1/v1",  # shared address space (CGNAT)
    "http://172.32.0.1/v1",  # just outside 172.16.0.0/12
    "http://0.0.0.0/v1",
    "http://[::]/v1",
    "http://localhost.example.com/v1",
]


@pytest.mark.parametrize("url", REFUSED_URLS)
def test_local_endpoint_rules(url):
    with pytest.raises(ValidationError):
        make(base_url=url)


ACCEPTED_URLS = [
    "http://localhost:9/v1/",
    "http://127.0.0.2:8080/v1",
    "http://[::1]:8080/v1",
    "http://10.0.0.5/v1",
    "http://172.16.0.1/v1",
    "http://172.31.255.254/v1",
    "http://192.168.1.5:8080/v1",
    "http://[fd12:3456::1]/v1",  # IPv6 unique local
    "http://[::ffff:192.168.1.5]/v1",  # IPv4-mapped private address
    "http://[::ffff:127.0.0.1]/v1",  # IPv4-mapped loopback
]


@pytest.mark.parametrize("url", ACCEPTED_URLS)
def test_local_and_private_endpoints_accepted(url):
    assert make(base_url=url).base_url == url.rstrip("/")


def test_hosted_url_without_hosted_flag_is_refused():
    for url in ("https://api.example.com/v1", "http://api.example.com/v1"):
        with pytest.raises(ValidationError):
            make(base_url=url)


@pytest.mark.parametrize(
    "hosted",
    [
        # Even a fully specified hosted profile is refused: the cap is not enforced.
        {"hosted_authorization": "synthetic note", "cost_cap_usd": 5},
        {"hosted_authorization": "synthetic note", "cost_cap_usd": 1e-9},
        {},
        {"base_url": "http://api.example.com/v1"},
        {"base_url": "http://127.0.0.1:8080/v1"},
    ],
)
def test_hosted_true_is_refused_at_load(hosted):
    values = {"base_url": "https://api.example.com/v1", "hosted": True} | hosted
    with pytest.raises(HostedRefused) as caught:
        make(**values)
    message = str(caught.value)
    assert "cost cap" in message and "Chad" in message
    assert isinstance(caught.value, ConfigError) and caught.value.exit_code == 2


# The authorized hosted path (hosted diagnostic, Chad, November 28, 2026).
HOSTED = {
    "hosted": True,
    "base_url": "https://openrouter.ai/api/v1",
    "model": "openai/gpt-6-luna",
    "api_key_env": "OPENROUTER_API_KEY",
    "embedding_base_url": "http://127.0.0.1:8081/v1",
    "embedding_api_key_env": "LOCAL_EMBEDDING_KEY",
    "temperature": None,
    "reasoning_effort": "medium",
    "hosted_authorization": config_module.HOSTED_AUTHORIZATION,
    "cost_cap_usd": 1.0,
    "total_cost_cap_usd": 15.0,
    "price_input_usd_per_mtok": 0.10,
    "price_output_usd_per_mtok": 0.50,
}


def test_authorized_hosted_config_loads():
    config = make(**HOSTED)
    settings = config.public_settings()
    assert (settings["hosted"], settings["reasoning_effort"]) == (True, "medium")
    assert settings["temperature"] is None and settings["cost_cap_usd"] == 1.0
    assert "OPENROUTER_API_KEY" not in json.dumps(settings)


@pytest.mark.parametrize(
    "missing",
    [
        "hosted_authorization",
        "cost_cap_usd",
        "total_cost_cap_usd",
        "price_input_usd_per_mtok",
        "price_output_usd_per_mtok",
        "embedding_base_url",
        "reasoning_effort",
    ],
)
def test_hosted_config_without_a_required_field_is_refused(missing):
    with pytest.raises(HostedRefused):
        make(**{k: v for k, v in HOSTED.items() if k != missing})


@pytest.mark.parametrize(
    "change",
    [
        {"base_url": "https://api.openai.com/v1"},
        {"base_url": "http://openrouter.ai/api/v1"},
        {"split": "assessed"},
        {"api_key_env": None, "api_key_file": "synthetic-key-file"},
        {"temperature": 0.6},
        {"enable_thinking": False},
        {"total_cost_cap_usd": 0.5},
        {"cost_cap_usd": 0.0},
        {"price_output_usd_per_mtok": -1.0},
        {"embedding_base_url": "https://openrouter.ai/api/v1"},
        {"hosted_authorization": "someone else"},
        {"model": "openai/gpt-6.2-astra"},
        {"cost_cap_usd": 1.5},
        {
            "model": "openai/gpt-5.6-sol",
            "cost_cap_usd": 6.0,
            "price_input_usd_per_mtok": 4.0,
            "price_output_usd_per_mtok": 20.0,
        },
        {"total_cost_cap_usd": 41.0},
        {"price_input_usd_per_mtok": 0.05},
        {"artifact_root": "/tmp/elsewhere"},
        {"embedding_api_key_env": None},
        {"embedding_api_key_env": "OPENROUTER_API_KEY"},
    ],
)
def test_hosted_config_outside_the_rules_is_refused(change):
    with pytest.raises((ValidationError, HostedRefused)):
        make(**(HOSTED | change))


def test_sol_within_its_ceiling_loads():
    sol = {"model": "openai/gpt-5.6-sol", "cost_cap_usd": 5.0}
    sol |= {"price_input_usd_per_mtok": 4.0, "price_output_usd_per_mtok": 20.0}
    assert make(**(HOSTED | sol)).cost_cap_usd == 5.0


def test_higher_prices_than_listed_are_accepted():
    assert make(**(HOSTED | {"price_output_usd_per_mtok": 0.75})).price_output_usd_per_mtok == 0.75


@pytest.mark.parametrize("name", config_module.SDK_HEADER_ENV)
def test_hosted_refused_while_an_sdk_header_variable_is_set(monkeypatch, name):
    monkeypatch.setenv(name, "synthetic-value")
    with pytest.raises(HostedRefused) as caught:
        make(**HOSTED)
    assert name in str(caught.value) and "synthetic-value" not in str(caught.value)


@pytest.mark.parametrize("field", [{"temperature": None}, {"reasoning_effort": "low"}])
def test_local_config_refuses_hosted_request_settings(field):
    with pytest.raises(ValidationError):
        make(**field)


def test_hosted_fields_stay_in_the_schema():
    assert {"hosted", "hosted_authorization", "cost_cap_usd"} <= set(RunConfig.model_fields)
    local = make(hosted=False, hosted_authorization="synthetic note", cost_cap_usd=5)
    assert local.hosted is False
    assert local.public_settings()["cost_cap_usd"] == 5


def test_hosted_config_file_is_refused_by_load_and_cli(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("BONSAI_HELP_API_KEY", SENTINEL)
    path = tmp_path / "hosted.json"
    path.write_text(
        json.dumps(
            {
                "base_url": "https://api.example.com/v1",
                "model": "synthetic-model",
                "embedding_model": "synthetic-embed",
                "seed": 1,
                "artifact_root": str(tmp_path / "runs"),
                "hosted": True,
                "hosted_authorization": "synthetic note",
                "cost_cap_usd": 5,
            }
        ),
        encoding="utf-8",
    )
    with pytest.raises(HostedRefused):
        load_config(path)

    def no_request(request):
        pytest.fail("a refused hosted config must make no request")

    transport = httpx.MockTransport(no_request)
    code = cli.main(["generate", "--config", str(path), "--run-id", "h1"], transport=transport)
    out, err = capsys.readouterr()
    assert code == 2
    assert err.startswith("error:") and "hosted" in err and "refused" in err
    assert "Traceback" not in err and SENTINEL not in out + err
    assert not (tmp_path / "runs").exists()


def test_exactly_one_credential_source():
    with pytest.raises(ValidationError):
        make(api_key_env=None, api_key_file=None)
    with pytest.raises(ValidationError):
        make(api_key_env="X", api_key_file="/some/key")
    assert make(api_key_env=None, api_key_file="/some/key").api_key_file == "/some/key"


def test_api_key_from_env_and_file(tmp_path, monkeypatch):
    monkeypatch.setenv("BONSAI_HELP_API_KEY", SENTINEL)
    assert make().api_key() == SENTINEL
    monkeypatch.delenv("BONSAI_HELP_API_KEY")
    with pytest.raises(ValueError):
        make().api_key()
    key = tmp_path / "key"
    key.write_text(SENTINEL + "\n", encoding="utf-8")
    assert make(api_key_env=None, api_key_file=str(key)).api_key() == SENTINEL
    with pytest.raises(ValueError):
        make(api_key_env=None, api_key_file=str(tmp_path / "missing")).api_key()


def test_credential_never_in_public_settings(tmp_path, monkeypatch):
    monkeypatch.setenv("BONSAI_HELP_API_KEY", SENTINEL)
    config = make()
    config.api_key()
    text = json.dumps(config.public_settings())
    assert SENTINEL not in text
    assert "api_key" not in text
    assert config.public_settings()["authentication"] == "environment"
    for bad in (
        {"seed": SENTINEL},
        {"base_url": SENTINEL},
        {"api_key_env": SENTINEL},
        {"api_key_env": SENTINEL, "api_key_file": SENTINEL},
    ):
        with pytest.raises(ValidationError) as caught:
            make(**bad)
        assert SENTINEL not in str(caught.value)


@pytest.mark.parametrize(
    "pasted",
    [
        SENTINEL,
        "sk-proj-AbCdEf0123456789XYZ",
        "synthetickeyvalue0123456789",  # lower case: a value, not a variable name
        "Bearer SYNTHETIC0123456789",
        "SYNTHETIC0123456789SYNTHETIC0123456789SYNTHETIC0123456789SYNTHETIC0",  # > 64
        "0SYNTHETIC",
    ],
)
def test_pasted_key_in_api_key_env_is_rejected_at_load(pasted, tmp_path, capsys):
    with pytest.raises(ValidationError) as caught:
        make(api_key_env=pasted)
    # Pydantic keeps the input in errors() unless include_input=False; every
    # rendered form (str, repr, the CLI message) must leave it out.
    errors = caught.value.errors(include_input=False)
    assert [e["loc"] for e in errors] == [("api_key_env",)]
    assert "environment variable" in errors[0]["msg"]
    for text in (str(caught.value), repr(caught.value), json.dumps(errors, default=str)):
        assert pasted not in text

    path = tmp_path / "pasted.json"
    path.write_text(
        json.dumps(
            {
                "base_url": "http://127.0.0.1:8080/v1",
                "model": "synthetic-model",
                "embedding_model": "synthetic-embed",
                "seed": 1,
                "artifact_root": str(tmp_path / "runs"),
                "api_key_env": pasted,
            }
        ),
        encoding="utf-8",
    )
    transport = httpx.MockTransport(lambda request: pytest.fail("no request expected"))
    code = cli.main(["generate", "--config", str(path), "--run-id", "p1"], transport=transport)
    out, err = capsys.readouterr()
    assert code == 2 and "api_key_env" in err
    assert pasted not in out + err


@pytest.mark.parametrize("name", ["BONSAI_HELP_API_KEY", "_X", "X1", "A" * 64])
def test_environment_variable_names_are_accepted(name):
    assert make(api_key_env=name).api_key_env == name


@pytest.mark.parametrize("short", ["tip", "none", "x", "local-key-0123"])
def test_short_api_key_is_refused_without_echoing_it(short, tmp_path, monkeypatch):
    monkeypatch.setenv("BONSAI_HELP_API_KEY", short)
    with pytest.raises(ValueError, match="the chat API key must be at least 16") as caught:
        make().api_key()
    assert short not in str(caught.value)
    key = tmp_path / "key"
    key.write_text(short + "\n", encoding="utf-8")
    with pytest.raises(ValueError, match="the chat API key must be at least 16") as caught:
        make(api_key_env=None, api_key_file=str(key)).api_key()
    assert short not in str(caught.value)


@pytest.mark.parametrize("short", ["tip", "none", "x", "local-key-0123"])
def test_short_embedding_key_is_named_as_the_embedding_key(short, tmp_path, monkeypatch):
    # The message names which key is short (chat or embedding), never its value.
    monkeypatch.setenv("BONSAI_HELP_API_KEY", SENTINEL)
    monkeypatch.setenv("BONSAI_HELP_EMBED_KEY", short)
    configured = make(embedding_api_key_env="BONSAI_HELP_EMBED_KEY")
    assert configured.api_key() == SENTINEL
    with pytest.raises(ValueError, match="the embedding API key must be at least 16") as caught:
        configured.embedding_api_key()
    assert short not in str(caught.value) and "chat" not in str(caught.value)
    key = tmp_path / "embed-key"
    key.write_text(short + "\n", encoding="utf-8")
    with pytest.raises(ValueError, match="the embedding API key must be at least 16") as caught:
        make(embedding_api_key_file=str(key)).embedding_api_key()
    assert short not in str(caught.value)


def test_artifact_root_rules(tmp_path):
    assert make(artifact_root="runs").artifact_root == "runs"
    assert make(artifact_root="runs/sub/run-1")
    assert make(artifact_root=str(REPO / "runs" / "x"))
    assert make(artifact_root=str(tmp_path))
    for bad in ["src", "data", str(REPO), "docs/out", "runs/../src", "submission"]:
        with pytest.raises(ValidationError):
            make(artifact_root=bad)


def test_range_limits_and_unknown_fields():
    with pytest.raises(ValidationError):
        make(timeout_seconds=301)
    with pytest.raises(ValidationError):
        make(max_attempts=6)
    with pytest.raises(ValidationError):
        make(model_sha256="ABC")
    with pytest.raises(ValidationError):
        make(fixtures_dir="x")


def test_prompt_needs_placeholders(tmp_path):
    good = tmp_path / "good.md"
    good.write_text("{category} {setup} {sections} {{literal}}", encoding="utf-8")
    text, digest = load_prompt(make(prompt_path=str(good)))
    assert text.startswith("{category}")
    import hashlib

    assert digest == hashlib.sha256(good.read_bytes()).hexdigest()
    for missing in ("{category}", "{setup}", "{sections}"):
        bad = tmp_path / "bad.md"
        bad.write_text("{category} {setup} {sections}".replace(missing, ""), encoding="utf-8")
        with pytest.raises(ValueError, match="placeholder"):
            load_prompt(make(prompt_path=str(bad)))
    with pytest.raises(ValueError):
        load_prompt(make(prompt_path=str(tmp_path / "absent.md")))


def test_committed_prompt_formats_and_names_fields():
    text, digest = load_prompt(make())
    assert len(digest) == 64
    rendered = text.format(category="c", setup="k: v", sections="S")
    for field in (
        "question",
        "answer",
        "equipment_problem",
        "tools_required",
        "steps",
        "safety_info",
        "tips",
        "cited_section_ids",
        "quotes",
        "section_id",
    ):
        assert field in rendered


def test_escaped_placeholder_is_rejected(tmp_path):
    bad = tmp_path / "escaped.md"
    bad.write_text("{{category}} {setup} {sections}", encoding="utf-8")
    with pytest.raises(ValueError, match="placeholder"):
        load_prompt(make(prompt_path=str(bad)))


def test_paths_resolve_against_repository_not_cwd(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    config = make()
    assert config.artifact_path() == REPO / "runs"
    assert config.prompt_file() == REPO / "prompts" / "generator-v1.md"
    assert load_prompt(config)[0]


EMBED_SENTINEL = "sk-embedding-sentinel-0123456789"


def test_embedding_endpoint_and_credential_default_to_the_chat_ones(monkeypatch):
    monkeypatch.setenv("BONSAI_HELP_API_KEY", SENTINEL)
    config = make()
    assert config.embedding_base_url is None
    assert config.embedding_endpoint() == config.base_url
    assert config.embedding_api_key() == SENTINEL
    settings = config.public_settings()
    assert settings["embedding_base_url"] == "http://127.0.0.1:8080/v1"
    assert settings["embedding_authentication"] == "shared"
    # Naming the chat endpoint explicitly is the same run identity as the default.
    explicit = make(embedding_base_url="http://127.0.0.1:8080/v1/")
    assert explicit.public_settings() == settings


def test_separate_embedding_endpoint_and_credential(tmp_path, monkeypatch):
    monkeypatch.setenv("BONSAI_HELP_API_KEY", SENTINEL)
    monkeypatch.setenv("BONSAI_HELP_EMBED_KEY", EMBED_SENTINEL)
    config = make(
        embedding_base_url="http://127.0.0.1:8081/v1/",
        embedding_api_key_env="BONSAI_HELP_EMBED_KEY",
    )
    assert config.base_url == "http://127.0.0.1:8080/v1"
    assert config.embedding_endpoint() == "http://127.0.0.1:8081/v1"
    assert (config.api_key(), config.embedding_api_key()) == (SENTINEL, EMBED_SENTINEL)
    settings = config.public_settings()
    assert settings["embedding_base_url"] == "http://127.0.0.1:8081/v1"
    assert settings["embedding_authentication"] == "environment"
    assert settings != make().public_settings()
    key = tmp_path / "embed-key"
    key.write_text(EMBED_SENTINEL + "\n", encoding="utf-8")
    by_file = make(embedding_api_key_file=str(key))
    assert by_file.embedding_api_key() == EMBED_SENTINEL
    assert by_file.public_settings()["embedding_authentication"] == "file"
    for config in (config, by_file):
        text = json.dumps(config.public_settings())
        assert EMBED_SENTINEL not in text and SENTINEL not in text
        assert "api_key" not in text and "BONSAI_HELP_EMBED_KEY" not in text
        assert str(key) not in text


@pytest.mark.parametrize("url", REFUSED_URLS + ["https://api.example.com/v1"])
def test_public_or_malformed_embedding_endpoint_is_refused_at_load(url):
    with pytest.raises(ValidationError) as caught:
        make(embedding_base_url=url)
    assert "embedding_base_url" in str(caught.value)


@pytest.mark.parametrize("url", ACCEPTED_URLS)
def test_local_embedding_endpoints_accepted(url):
    assert make(embedding_base_url=url).embedding_endpoint() == url.rstrip("/")


def test_hosted_refusal_comes_first_for_a_public_embedding_endpoint():
    with pytest.raises(HostedRefused):
        make(hosted=True, embedding_base_url="https://api.example.com/v1")


def test_at_most_one_embedding_credential_source():
    with pytest.raises(ValidationError) as caught:
        make(embedding_api_key_env="BONSAI_HELP_EMBED_KEY", embedding_api_key_file="/some/key")
    assert "embedding_api_key_env" in str(caught.value)
    assert make(embedding_api_key_file="/some/key").embedding_api_key_file == "/some/key"


def test_embedding_key_is_never_echoed_by_validation_or_reading(tmp_path, monkeypatch):
    # A pasted key in the environment-variable field is refused without being shown.
    with pytest.raises(ValidationError) as caught:
        make(embedding_api_key_env=EMBED_SENTINEL)
    errors = caught.value.errors(include_input=False)
    assert [e["loc"] for e in errors] == [("embedding_api_key_env",)]
    for text in (str(caught.value), repr(caught.value), json.dumps(errors, default=str)):
        assert EMBED_SENTINEL not in text
    with pytest.raises(ValidationError) as caught:
        make(embedding_api_key_env=EMBED_SENTINEL, embedding_api_key_file=EMBED_SENTINEL)
    assert EMBED_SENTINEL not in str(caught.value)
    # A missing, unreadable or short embedding key fails with the embedding source named.
    monkeypatch.delenv("BONSAI_HELP_EMBED_KEY", raising=False)
    with pytest.raises(ValueError, match="embedding API key is missing"):
        make(embedding_api_key_env="BONSAI_HELP_EMBED_KEY").embedding_api_key()
    with pytest.raises(ValueError, match="embedding API-key file"):
        make(embedding_api_key_file=str(tmp_path / "absent")).embedding_api_key()
    short = "embed-short-key"
    monkeypatch.setenv("BONSAI_HELP_EMBED_KEY", short)
    with pytest.raises(ValueError, match="embedding API key must be at least 16") as caught:
        make(embedding_api_key_env="BONSAI_HELP_EMBED_KEY").embedding_api_key()
    assert short not in str(caught.value)


def test_cli_names_a_refused_embedding_endpoint(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("BONSAI_HELP_API_KEY", SENTINEL)
    path = tmp_path / "public-embed.json"
    path.write_text(
        json.dumps(
            {
                "base_url": "http://127.0.0.1:8080/v1",
                "embedding_base_url": "http://example.com/v1",
                "model": "synthetic-model",
                "embedding_model": "synthetic-embed",
                "seed": 1,
                "artifact_root": str(tmp_path / "runs"),
            }
        ),
        encoding="utf-8",
    )
    transport = httpx.MockTransport(lambda request: pytest.fail("no request expected"))
    for argv in (["generate", "--run-id", "e1"], ["gate", "--run-id", "e1"]):
        code = cli.main([argv[0], "--config", str(path), *argv[1:]], transport=transport)
        out, err = capsys.readouterr()
        assert code == 2 and err.startswith("error: invalid run config")
        assert "embedding_base_url" in err and SENTINEL not in out + err
    assert not (tmp_path / "runs").exists()
