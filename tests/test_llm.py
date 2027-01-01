import json

import pytest

from agent.llm import LLMClient, Reply
from agent.prompts import build_prompt, extract_code


def fake_send(model, messages, temperature, seed):
    return Reply("```python\nx = 1\n```", prompt_tokens=10, completion_tokens=5)


def failing_send(model, messages, temperature, seed):
    raise ConnectionError("no network")


def read_log(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def test_call_is_logged(tmp_path):
    log = tmp_path / "llm.jsonl"
    client = LLMClient(log, send=fake_send)
    client.ask([{"role": "user", "content": "hi"}])
    client.ask([{"role": "user", "content": "again"}])

    first, second = read_log(log)
    assert first["messages"][0]["content"] == "hi"
    assert first["response"].startswith("```")
    assert (first["prompt_tokens"], first["completion_tokens"]) == (10, 5)
    assert first["time"] and first["model"] and first["seed"] == 42
    assert second["messages"][0]["content"] == "again"


def test_failed_call_is_logged(tmp_path):
    log = tmp_path / "llm.jsonl"
    with pytest.raises(ConnectionError):
        LLMClient(log, send=failing_send).ask([])

    [record] = read_log(log)
    assert "no network" in record["error"]


def test_prompt_lists_the_gaps():
    [message] = build_prompt("demo.m", "a = 1\nb = 2", [2], [[1, 2]])
    assert "[2]" in message["content"]
    assert "   2: b = 2" in message["content"]
    assert "demo.m" in message["content"]


def test_extract_code():
    assert extract_code("Here:\n```python\nx = 1\n```") == "x = 1\n"
    with pytest.raises(ValueError, match="no Python code block"):
        extract_code("sorry")
