class AgentMemory:
    def __init__(self, max_messages=20):
        if max_messages < 2:
            raise ValueError("Memory limit must be at least two")
        self.messages = []
        self.max_messages = max_messages

    def add(self, role, content):
        self.messages.append({
            "role": role,
            "content": content
        })
        self.messages = self.messages[-self.max_messages:]

    def get(self):
        return [message.copy() for message in self.messages]

    def clear(self):
        self.messages.clear()
