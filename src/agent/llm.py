# Call the language model and log every request(FR-9)

import json
import time
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

DEFAULT_MODEL = "gpt-4o-mini-2024-07-18"


@dataclass
class Reply:
    text: str
    prompt_tokens: int
    completion_tokens: int


def openai_send(model, messages, temperature, seed):
    # send one request to OpenAI. The key is read from OPENAI_API_KEY
    from openai import OpenAI

    response = OpenAI().chat.completions.create(
        model=model, messages=messages, temperature=temperature, seed=seed
    )
    return Reply(
        text=response.choices[0].message.content or "",
        prompt_tokens=response.usage.prompt_tokens,
        completion_tokens=response.usage.completion_tokens,
    )


class LLMClient:
    def __init__(
        self, log_file, model=DEFAULT_MODEL, temperature=0.0, seed=42, send=openai_send
    ):
        self.log_file = Path(log_file)
        self.model = model
        self.temperature = temperature
        self.seed = seed
        self.send = send

    def ask(self, messages):
        # return the model's reply
        # the call is logged even if it fails
        record = {
            "time": datetime.now().astimezone().isoformat(),
            "model": self.model,
            "temperature": self.temperature,
            "seed": self.seed,
            "messages": messages,
        }
        start = time.monotonic()
        try:
            reply = self.send(self.model, messages, self.temperature, self.seed)
            record["response"] = reply.text
            record["prompt_tokens"] = reply.prompt_tokens
            record["completion_tokens"] = reply.completion_tokens
            return reply
        except Exception as error:
            record["error"] = f"{type(error).__name__}: {error}"
            raise
        finally:
            record["seconds"] = round(time.monotonic() - start, 2)
            self._write(record)

    def _write(self, record):
        self.log_file.parent.mkdir(parents=True, exist_ok=True)
        with self.log_file.open("a", encoding="utf-8") as log:
            log.write(json.dumps(record, ensure_ascii=False) + "\n")
