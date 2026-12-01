import json
from urllib.request import Request, urlopen


class LLMClient:
    def __init__(self, model="qwen2.5:1.5b"):
        self.model = model

    def chat(self, messages):
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False
        }

        request = Request(
            "http://127.0.0.1:11434/api/chat",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with urlopen(request, timeout=180) as response:
            return json.loads(response.read())["message"]["content"]

    def structured_chat(self, messages, schema):
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "format": schema,
            "options": {"temperature": 0}
        }

        request = Request(
            "http://127.0.0.1:11434/api/chat",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with urlopen(request, timeout=180) as response:
            return json.loads(response.read())["message"]["content"]
