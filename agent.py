from llm_client import LLMClient
from memory import AgentMemory


class Agent:
    def __init__(self, name, role, client=None):
        self.name = name
        self.role = role
        self.client = client or LLMClient()
        self.memory = AgentMemory()

    def run(self, task):
        if not task.strip():
            raise ValueError("Task cannot be empty")

        messages = [
            {
                "role": "system",
                "content": self.role
            }
        ]

        messages.extend(self.memory.get())
        messages.append({
            "role": "user",
            "content": task
        })

        answer = self.client.chat(messages)

        self.memory.add("user", task)
        self.memory.add("assistant", answer)

        return answer
