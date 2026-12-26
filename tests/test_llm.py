import json

import pytest
from pydantic import BaseModel

from patchwhisperer.analysis import llm as llm_module
from patchwhisperer.analysis.llm import (
    FakeLLMClient,
    LLMClient,
    extract_json,
    render_prompt,
)


class M(BaseModel):
    x: int


def test_extract_plain():
    assert json.loads(extract_json('{"x": 1}')) == {"x": 1}


def test_extract_fenced():
    assert json.loads(extract_json('sure!\n```json\n{"x": 2}\n```\ndone')) == {"x": 2}


def test_extract_embedded():
    assert json.loads(extract_json('pre {"x": 3} post')) == {"x": 3}


def test_fake_client():
    llm = FakeLLMClient({"# Task: systems analysis": {"x": 5}})
    out = llm.complete_json("sys", "blah\n# Task: systems analysis\nblah", M)
    assert out.x == 5


def test_validation_retry(monkeypatch):
    calls = []

    class FakeCompletions:
        def create(self, **kw):
            calls.append(kw["messages"])
            if len(calls) == 1:
                content = "not json"
            else:
                content = '{"x": 7}'
            return type(
                "R",
                (),
                {
                    "usage": type(
                        "U", (), {"prompt_tokens": 10, "completion_tokens": 5}
                    ),
                    "choices": [
                        type(
                            "C",
                            (),
                            {
                                "message": type("Msg", (), {"content": content}),
                                "finish_reason": "stop",
                            },
                        )
                    ],
                },
            )()

    def fake_init(self, **kw):
        self.model = "fake"
        self.usage = {"prompt_tokens": 0, "completion_tokens": 0}

    monkeypatch.setattr(LLMClient, "__init__", fake_init)
    llm = LLMClient()
    llm.client = type(
        "C", (), {"chat": type("Ch", (), {"completions": FakeCompletions()})}
    )()
    out = llm.complete_json("sys", "user", M)
    assert out.x == 7
    assert len(calls) == 2
    assert "Return only the corrected JSON" in calls[1][-1]["content"]
    assert llm.usage == {"prompt_tokens": 20, "completion_tokens": 10}


def test_validation_failure_raises(monkeypatch):
    class FakeCompletions:
        def create(self, **kw):
            return type(
                "R",
                (),
                {
                    "usage": None,
                    "choices": [
                        type(
                            "C",
                            (),
                            {
                                "message": type("Msg", (), {"content": "bad"}),
                                "finish_reason": "stop",
                            },
                        )
                    ],
                },
            )()

    def fake_init(self, **kw):
        self.model = "fake"
        self.usage = {"prompt_tokens": 0, "completion_tokens": 0}

    monkeypatch.setattr(LLMClient, "__init__", fake_init)
    llm = LLMClient()
    llm.client = type(
        "C", (), {"chat": type("Ch", (), {"completions": FakeCompletions()})}
    )()
    with pytest.raises(RuntimeError):
        llm.complete_json("sys", "user", M, retries=1)


def _resp(content, finish_reason="stop"):
    choice = type(
        "C",
        (),
        {
            "message": type("Msg", (), {"content": content}),
            "finish_reason": finish_reason,
        },
    )()
    return type(
        "R",
        (),
        {"usage": None, "choices": [choice]},
    )()


def _stub_client(monkeypatch, responses):
    seen_tokens = []

    class FakeCompletions:
        def create(self, **kw):
            seen_tokens.append(kw["max_tokens"])
            return responses[min(len(seen_tokens) - 1, len(responses) - 1)]

    def fake_init(self, **kw):
        self.model = "fake"
        self.usage = {"prompt_tokens": 0, "completion_tokens": 0}

    monkeypatch.setattr(LLMClient, "__init__", fake_init)
    llm = LLMClient()
    llm.client = type(
        "C", (), {"chat": type("Ch", (), {"completions": FakeCompletions()})}
    )()
    return llm, seen_tokens


def test_truncation_retries_with_double_tokens(monkeypatch):
    llm, seen = _stub_client(monkeypatch, [_resp('{"x":', "length"), _resp('{"x": 9}')])
    out = llm.complete_json("sys", "user", M, max_tokens=100)
    assert out.x == 9
    assert seen == [100, 200]


def test_double_truncation_raises(monkeypatch, tmp_path):
    raw = tmp_path / "raw.txt"
    llm, _ = _stub_client(
        monkeypatch, [_resp('{"x":', "length"), _resp('{"x": 9', "length")]
    )
    with pytest.raises(RuntimeError, match="truncated"):
        llm.complete_json("sys", "user", M, max_tokens=100, raw_path=raw)
    assert raw.read_text() == '{"x": 9'


def test_render_prompt_refuses_an_unfilled_placeholder():
    with pytest.raises(ValueError, match="notes"):
        render_prompt("stage6_kb_update", patch_title="x")


def test_render_prompt_allows_braces_inside_values(tmp_path, monkeypatch):
    (tmp_path / "p.md").write_text("Notes: {{notes}}")
    monkeypatch.setattr(llm_module, "PROMPTS_DIR", tmp_path)
    assert render_prompt("p", notes="use {{this}}") == "Notes: use {{this}}"


def test_offline_cli_import_does_not_load_provider():
    import subprocess
    import sys

    subprocess.run(
        [sys.executable, "-c",
         "import sys, patchwhisperer.cli; assert 'openai' not in sys.modules"],
        check=True,
    )


def test_session_id_is_stable_across_retries_and_new_per_conversation():
    import httpx
    import openai

    sent = []

    def respond(request):
        sent.append(request.headers["CommandCode-Session-Id"])
        content = "not json" if len(sent) == 1 else '{"x": 7}'
        return httpx.Response(200, json={
            "id": "1", "object": "chat.completion", "created": 0, "model": "m",
            "choices": [{"index": 0, "finish_reason": "stop",
                         "message": {"role": "assistant", "content": content}}],
        })

    llm = LLMClient(base_url="https://provider.test/v1", api_key="k", model="m")
    llm.client = openai.OpenAI(
        base_url="https://provider.test/v1", api_key="k",
        http_client=httpx.Client(transport=httpx.MockTransport(respond)),
    )
    llm.complete_json("sys", "user", M)
    llm.complete_json("sys", "user", M)
    first, retry, second = sent
    assert first == retry != second
