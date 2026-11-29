"""Exercise the real SDK/Instructor boundary with synthetic HTTP responses."""

import json
import logging
from copy import deepcopy

import httpx
import pytest
from fakes import (
    FAKE_BASE_URL,
    FAKE_KEY,
    FAKE_MESSAGES,
    FAKE_MODEL,
    completion,
    embedding_response,
    fake_transport,
    fixed_response,
    synthetic_generation,
)

from bonsai_help.model_client import EmbeddingClient, EmbeddingError, InstructorClient
from bonsai_help.schemas import GenerationOutput

KEY = FAKE_KEY
MESSAGES = FAKE_MESSAGES


def make_client(transport, **kwargs):
    return InstructorClient(
        base_url=FAKE_BASE_URL,
        model=FAKE_MODEL,
        api_key=KEY,
        response_model=GenerationOutput,
        _transport=transport.transport,
        **kwargs,
    )


@pytest.mark.parametrize("mode", ["json", "tools"])
def test_valid_response_uses_one_request_and_retains_completion(mode):
    tool = "GenerationOutput" if mode == "tools" else None
    fake = fixed_response(completion(json.dumps(synthetic_generation()), tool_name=tool))
    messages = deepcopy(MESSAGES)
    with make_client(fake, mode=mode, timeout_seconds=2.5) as client:
        result = client.generate(messages)

    assert len(fake.calls) == 1
    assert str(fake.calls[0].url) == FAKE_BASE_URL + "/chat/completions"
    body = fake.bodies()[0]
    assert body["model"] == FAKE_MODEL
    assert body["temperature"] == 0.6
    assert body["max_tokens"] == 1200
    assert fake.calls[0].extensions["timeout"]["read"] == 2.5
    assert result.item.model_dump() == synthetic_generation()
    assert result.raw_response["id"] == "test-completion-1"
    assert result.raw_response["usage"]["total_tokens"] == 30
    assert result.response_model == "synthetic-model-revision"
    assert result.error is None
    assert messages == MESSAGES


def test_thinking_unset_sends_no_chat_template_kwargs():
    fake = fixed_response(completion(json.dumps(synthetic_generation())))
    with make_client(fake) as client:
        assert client.generate(deepcopy(MESSAGES)).error is None
    assert "chat_template_kwargs" not in fake.bodies()[0]


@pytest.mark.parametrize("enabled", [False, True])
def test_thinking_setting_sends_exactly_that_chat_template_kwarg(enabled):
    fake = fixed_response(completion(json.dumps(synthetic_generation())))
    with make_client(fake, enable_thinking=enabled) as client:
        result = client.generate(deepcopy(MESSAGES))
    assert result.error is None
    assert len(fake.calls) == 1
    body = fake.bodies()[0]
    assert body["chat_template_kwargs"] == {"enable_thinking": enabled}
    assert body["chat_template_kwargs"]["enable_thinking"] is enabled
    # The other request fields are unchanged by the setting.
    assert (body["model"], body["temperature"], body["max_tokens"]) == (FAKE_MODEL, 0.6, 1200)


@pytest.mark.parametrize("value", ["false", 0, 1, "true"])
def test_non_bool_thinking_setting_fails_before_network(value):
    fake = fake_transport(lambda request: pytest.fail("No HTTP request should be made"))
    with pytest.raises(ValueError, match="enable_thinking"):
        make_client(fake, enable_thinking=value)


@pytest.mark.parametrize(
    "content", ["not valid JSON", json.dumps({"item": {"question": "Missing fields"}})]
)
def test_malformed_or_invalid_output_is_returned_without_hidden_retry(content):
    fake = fixed_response(completion(content))
    with make_client(fake) as client:
        result = client.generate(MESSAGES)

    assert len(fake.calls) == 1
    assert result.item is None
    assert result.error
    assert result.error_type
    assert result.raw_response["choices"][0]["message"]["content"] == content


@pytest.mark.parametrize("status", [401, 429, 500])
def test_http_failures_are_one_attempt_and_preserve_error_body(status):
    fake = fixed_response({"error": {"message": "synthetic server error"}}, status)
    with make_client(fake) as client:
        result = client.generate(MESSAGES)

    assert len(fake.calls) == 1
    assert result.item is None
    assert result.error
    assert "synthetic server error" in json.dumps(result.raw_response)


def test_timeout_returns_failure_without_transport_retry():
    def handler(request):
        raise httpx.ReadTimeout("synthetic timeout", request=request)

    fake = fake_transport(handler)
    with make_client(fake) as client:
        result = client.generate(MESSAGES)

    assert len(fake.calls) == 1
    assert result.item is None
    assert result.raw_response is None
    assert result.error_type == "APITimeoutError"


@pytest.mark.parametrize("kind", ["truncated", "broken_envelope", "not_json"])
def test_unparseable_or_truncated_completion_still_retains_response_body(kind):
    raw = completion('{"item":{"question":"truncated')
    raw["choices"][0]["finish_reason"] = "length"
    if kind == "broken_envelope":
        raw = {"unexpected": "not a chat completion"}

    def handler(request):
        if kind == "not_json":
            return httpx.Response(200, text="synthetic invalid HTTP response")
        return httpx.Response(200, json=raw)

    fake = fake_transport(handler)
    with make_client(fake) as client:
        result = client.generate(MESSAGES)

    assert len(fake.calls) == 1
    assert result.item is None
    assert result.error
    assert result.raw_response == ("synthetic invalid HTTP response" if kind == "not_json" else raw)


def test_credential_echoed_in_the_item_is_a_failed_attempt_not_a_rewritten_item():
    payload = synthetic_generation()
    payload["item"]["answer"] += f" Echoed credential: {KEY}"
    fake = fixed_response(completion(json.dumps(payload)))
    with make_client(fake) as client:
        result = client.generate(MESSAGES)

    assert len(fake.calls) == 1
    assert result.item is None
    assert result.error_type == "CredentialEcho"
    assert "credential" in result.error and KEY not in result.error
    raw = json.dumps(result.raw_response)
    assert KEY not in raw and "[REDACTED]" in raw
    assert result.response_model == "synthetic-model-revision"


def _json_escaped(text):
    """The text as a model could write it inside a JSON string: first character escaped."""
    return f"\\u{ord(text[0]):04x}" + text[1:]


@pytest.mark.parametrize("mode", ["json", "tools"])
@pytest.mark.parametrize("where", ["item", "rejected_field"])
def test_json_escaped_credential_echo_does_not_survive_in_the_raw_body(mode, where):
    payload = synthetic_generation()
    if where == "item":
        payload["item"]["answer"] += f" Echoed credential: {KEY}"
    else:
        payload["item"]["unexpected_field"] = f"Echoed credential: {KEY}"
    content = json.dumps(payload).replace(KEY, _json_escaped(KEY))
    assert KEY not in content
    tool = "GenerationOutput" if mode == "tools" else None
    with make_client(fixed_response(completion(content, tool_name=tool)), mode=mode) as client:
        result = client.generate(MESSAGES)

    assert result.item is None
    if where == "item":
        assert result.error_type == "CredentialEcho"
    stored = json.dumps(result.raw_response) + result.error
    for fragment in (KEY, KEY[1:], _json_escaped(KEY)):
        assert fragment not in stored
    assert "[REDACTED" in json.dumps(result.raw_response)
    assert result.raw_response["id"] == "test-completion-1"
    assert result.raw_response["usage"]["total_tokens"] == 30


@pytest.mark.parametrize("where", ["metadata", "dict_key", "model"])
def test_credential_echoed_only_in_the_raw_body_is_a_failed_attempt(where):
    raw = completion(json.dumps(synthetic_generation()))
    if where == "metadata":
        raw["extra_metadata"] = {"nested": [f"echo {KEY}"]}
    elif where == "dict_key":
        raw["extra_metadata"] = {KEY: "synthetic"}
    else:
        raw["model"] = f"model-{KEY}"
    with make_client(fixed_response(raw)) as client:
        result = client.generate(MESSAGES)

    assert result.item is None
    assert result.error_type == "CredentialEcho"
    assert KEY not in json.dumps(result.raw_response) + result.error
    assert KEY not in (result.response_model or "")


def test_clean_item_is_kept_verbatim_and_auth_fields_are_redacted():
    payload = synthetic_generation()
    payload["item"]["answer"] = "If none of the walls appear, check the next tips panel."
    payload["item"]["tips"] = ["Keep the tip short; none of the API keys belong here."]
    content = json.dumps(payload)
    raw = completion(content)
    raw["extra_metadata"] = {"authorization": "Bearer unrelated-secret", "note": "plain"}
    with make_client(fixed_response(raw)) as client:
        result = client.generate(MESSAGES)

    assert result.error is None and result.error_type is None
    assert result.item.model_dump() == payload
    assert result.raw_response["choices"][0]["message"]["content"] == content
    assert result.raw_response["extra_metadata"] == {
        "authorization": "[REDACTED]",
        "note": "plain",
    }


def test_clean_item_with_json_escapes_keeps_its_raw_content_verbatim():
    payload = synthetic_generation()
    payload["item"]["answer"] = "Set the façade offset, then press Enter.\nThe path is C:\\temp."
    content = json.dumps(payload)
    assert "\\u00e7" in content and "\\n" in content
    with make_client(fixed_response(completion(content))) as client:
        result = client.generate(MESSAGES)

    assert result.error is None
    assert result.item.model_dump() == payload
    assert result.raw_response["choices"][0]["message"]["content"] == content


@pytest.mark.parametrize("short", ["tip", "none", "x", "local-key-0123"])
def test_short_api_key_is_refused_before_network(short):
    fake = fake_transport(lambda request: pytest.fail("No HTTP request should be made"))
    with pytest.raises(ValueError, match="the chat API key must be at least 16") as caught:
        InstructorClient(
            base_url=FAKE_BASE_URL,
            model=FAKE_MODEL,
            api_key=short,
            response_model=GenerationOutput,
            _transport=fake.transport,
        )
    assert short not in str(caught.value)
    with pytest.raises(ValueError, match="the embedding API key must be at least 16") as caught:
        EmbeddingClient(
            base_url=FAKE_BASE_URL,
            model="synthetic-embedding",
            api_key=short,
            _transport=fake.transport,
        )
    assert short not in str(caught.value)
    assert not fake.calls


@pytest.mark.parametrize("prefix", ["", "malformed response containing "])
def test_failed_response_and_error_redact_echoed_credential(caplog, prefix):
    raw = completion(prefix + KEY)
    caplog.set_level(logging.ERROR, logger="instructor.v2.retry")
    with make_client(fixed_response(raw)) as client:
        result = client.generate(MESSAGES)

    assert result.item is None
    for fragment in (KEY, KEY[-16:]):
        assert fragment not in json.dumps(result.raw_response)
        assert fragment not in result.error
        assert fragment not in caplog.text
    assert "[REDACTED]" in json.dumps(result.raw_response)
    assert any(record.levelno == logging.ERROR for record in caplog.records)
    assert "[REDACTED]" in caplog.text
    assert "json_invalid" in caplog.text
    assert "json_invalid" in result.error


def test_schema_diagnostics_retain_field_details_without_echoed_input(caplog):
    payload = synthetic_generation()
    payload["item"]["steps"] = "long invalid list value containing " + KEY
    with make_client(fixed_response(completion(json.dumps(payload)))) as client:
        result = client.generate(MESSAGES)

    assert result.item is None
    for fragment in (KEY, KEY[-16:]):
        assert fragment not in result.error
        assert fragment not in caplog.text
    assert "steps" in result.error
    assert "list_type" in result.error
    assert "list_type" in caplog.text
    assert "input_value=[REDACTED]" in result.error


def test_http_error_redacts_credential_from_body_and_message(caplog):
    fake = fixed_response({"error": {"message": f"Invalid credential {KEY}"}}, 401)
    with make_client(fake) as client:
        result = client.generate(MESSAGES)

    assert KEY not in json.dumps(result.raw_response) + result.error
    assert "[REDACTED]" in result.error
    assert KEY not in caplog.text


# The hosted request shape (hosted diagnostic, Chad, November 28, 2026).


def test_hosted_request_has_no_temperature_and_asks_for_reasoning():
    fake = fixed_response(completion(json.dumps(synthetic_generation())))
    with make_client(fake, temperature=None, reasoning_effort="medium") as client:
        assert client.generate(deepcopy(MESSAGES)).error is None
    body = fake.bodies()[0]
    assert "temperature" not in body
    assert body["reasoning"] == {"effort": "medium"}
    # Usage comes in every OpenRouter response; the deprecated usage.include is not sent.
    assert "usage" not in body
    assert "chat_template_kwargs" not in body and "user" not in body


def test_hosted_request_sends_no_attribution_headers():
    fake = fixed_response(completion(json.dumps(synthetic_generation())))
    with make_client(fake, temperature=None, reasoning_effort="low") as client:
        client.generate(deepcopy(MESSAGES))
    headers = {name.lower() for name in fake.calls[0].headers}
    assert not {"http-referer", "x-title", "referer"} & headers


def test_local_request_shape_is_unchanged():
    fake = fixed_response(completion(json.dumps(synthetic_generation())))
    with make_client(fake) as client:
        client.generate(deepcopy(MESSAGES))
    body = fake.bodies()[0]
    assert body["temperature"] == 0.6
    assert "reasoning" not in body and "usage" not in body


def test_hosted_error_body_is_redacted(caplog):
    fake = fixed_response({"error": {"message": f"Invalid credential {KEY}"}}, 401)
    with make_client(fake, temperature=None, reasoning_effort="medium") as client:
        result = client.generate(MESSAGES)
    assert KEY not in json.dumps(result.raw_response) + result.error
    assert KEY not in caplog.text


@pytest.mark.parametrize(
    "kwargs",
    [
        {"reasoning_effort": "extreme", "temperature": None},
        {"reasoning_effort": "medium", "temperature": None, "enable_thinking": True},
    ],
)
def test_bad_hosted_settings_fail_before_network(kwargs):
    fake = fixed_response(completion(json.dumps(synthetic_generation())))
    with pytest.raises(ValueError):
        make_client(fake, **kwargs)
    assert not fake.calls


PROXY_ENV = ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY")


def _chat_client(base_url):
    return InstructorClient(
        base_url=base_url, model=FAKE_MODEL, api_key=KEY, response_model=GenerationOutput
    )


def _embedding_client(base_url):
    return EmbeddingClient(base_url=base_url, model="synthetic-embedding", api_key=KEY)


@pytest.mark.parametrize("factory", [_chat_client, _embedding_client], ids=["chat", "embedding"])
@pytest.mark.parametrize("proxy_var", PROXY_ENV)
def test_production_transport_ignores_environment_proxies(monkeypatch, factory, proxy_var):
    for name in (*PROXY_ENV, "NO_PROXY", "REQUEST_METHOD"):
        monkeypatch.delenv(name, raising=False)
        monkeypatch.delenv(name.lower(), raising=False)
    monkeypatch.setenv(proxy_var, "http://127.0.0.1:9")
    # httpx maps HTTPS_PROXY to https:// URLs only, so that case uses an https endpoint.
    base_url = FAKE_BASE_URL.replace("http://", "https://", proxy_var == "HTTPS_PROXY")
    endpoint = httpx.URL(base_url + "/chat/completions")

    with httpx.Client(trust_env=True) as control:
        assert control._transport_for_url(endpoint) is not control._transport

    with factory(base_url) as client:
        transport_client = client._sdk._client
        assert transport_client._transport_for_url(endpoint) is transport_client._transport
        assert not transport_client._mounts


@pytest.mark.parametrize(
    "kwargs",
    [
        {"mode": "unsupported"},
        {"timeout_seconds": 0},
        {"timeout_seconds": float("inf")},
        {"max_tokens": 0},
        {"max_tokens": True},
        {"temperature": float("nan")},
    ],
)
def test_invalid_client_settings_fail_before_network(kwargs):
    fake = fake_transport(lambda request: pytest.fail("No HTTP request should be made"))
    with pytest.raises(ValueError):
        make_client(fake, **kwargs)


def make_embedder(transport, **kwargs):
    return EmbeddingClient(
        base_url=FAKE_BASE_URL,
        model="synthetic-embedding",
        api_key=KEY,
        timeout_seconds=2.5,
        _transport=transport.transport,
        **kwargs,
    )


def test_embeddings_use_one_request_and_return_vectors():
    vectors = [[0.1, 0.2, 0.3], [0.3, 0.2, 0.1]]
    fake = fixed_response(embedding_response(vectors))
    with make_embedder(fake) as embedder:
        result = embedder.embed(["first", "second"])

    assert result == vectors
    assert len(fake.calls) == 1
    assert str(fake.calls[0].url) == FAKE_BASE_URL + "/embeddings"
    body = fake.bodies()[0]
    assert body["model"] == "synthetic-embedding"
    assert body["input"] == ["first", "second"]


def test_embedding_empty_input_makes_no_request():
    fake = fake_transport(lambda request: pytest.fail("No HTTP request should be made"))
    with make_embedder(fake) as embedder:
        assert embedder.embed([]) == []


@pytest.mark.parametrize(
    "vectors",
    [
        [[0.1, 0.2]],  # wrong count for two texts
        [[0.1, 0.2], [0.1]],  # ragged
        [[], []],  # empty dimensions
        [[0.1, 0.2], [0.1, 0.2], [0.3, 0.4]],  # extra vector
    ],
)
def test_embedding_shape_errors(vectors):
    with make_embedder(fixed_response(embedding_response(vectors))) as embedder:
        with pytest.raises(EmbeddingError):
            embedder.embed(["first", "second"])


@pytest.mark.parametrize("status", [401, 500])
def test_embedding_transport_failure_is_typed_and_not_retried(status):
    fake = fixed_response({"error": {"message": f"synthetic failure {KEY}"}}, status)
    with make_embedder(fake) as embedder:
        with pytest.raises(EmbeddingError) as excinfo:
            embedder.embed(["first"])

    assert len(fake.calls) == 1
    assert KEY not in str(excinfo.value)


def test_embedding_timeout_is_typed():
    def handler(request):
        raise httpx.ConnectTimeout("synthetic timeout", request=request)

    fake = fake_transport(handler)
    with make_embedder(fake) as embedder:
        with pytest.raises(EmbeddingError):
            embedder.embed(["first"])
    assert len(fake.calls) == 1
