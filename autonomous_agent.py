import json
from llm_client import LLMClient
from tools import default_registry
from storage import PersistentMemory


class AutonomousAgent:
    def __init__(self, client=None, memory=None):
        self.client = client or LLMClient()
        self.registry = default_registry()
        self.memory = memory or PersistentMemory()

    def run(self, task):
        if not task.strip():
            raise ValueError("Task cannot be empty")

        schema = {
            "type": "object",
            "properties": {
                "tool": {
                    "type": "string",
                    "enum": [
                        "calculator",
                        "analyze_text",
                        "answer"
                    ]
                },
                "args": {
                    "type": "object",
                    "properties": {
                        "a": {"type": "number"},
                        "b": {"type": "number"},
                        "operation": {
                            "type": "string",
                            "enum": [
                                "add", "subtract",
                                "multiply", "divide"
                            ]
                        },
                        "text": {"type": "string"}
                    }
                }
            },
            "required": ["tool", "args"]
        }

        prompt = """
Select the appropriate tool for the task.

For arithmetic, use calculator.
Example:
{"tool":"calculator","args":{"a":25,"b":12,"operation":"multiply"}}

For counting words or characters, use analyze_text.
Example:
{"tool":"analyze_text","args":{"text":"Hello world"}}

For general questions, use answer.
Example:
{"tool":"answer","args":{"text":"Your answer"}}

Return only the requested JSON object.
"""

        messages = [
            {"role": "system", "content": prompt},
            {"role": "user", "content": task}
        ]

        if hasattr(self.client, "structured_chat"):
            raw = self.client.structured_chat(messages, schema)
        else:
            raw = self.client.chat(messages)

        action = json.loads(raw)

        if not isinstance(action, dict):
            raise ValueError("Invalid model response")

        tool = action.get("tool")
        args = action.get("args")

        if not isinstance(args, dict):
            raise ValueError("Invalid tool arguments")

        if tool == "calculator":
            a = args.get("a")
            b = args.get("b")
            operation = args.get("operation")

            if type(a) not in (int, float) or type(b) not in (int, float):
                raise ValueError("Calculator requires numbers")

            result = self.registry.execute(
                tool, a=a, b=b, operation=operation
            )

        elif tool == "analyze_text":
            text = args.get("text")
            if not isinstance(text, str):
                raise ValueError("Text is required")
            result = self.registry.execute(tool, text=text)

        elif tool == "answer":
            result = args.get("text")
            if not isinstance(result, str):
                raise ValueError("Invalid answer")

        else:
            raise ValueError(f"Invalid tool selected: {tool}")

        output = {
            "task": task,
            "tool": tool,
            "result": result
        }

        self.memory.save(task, json.dumps(output))

        return output
