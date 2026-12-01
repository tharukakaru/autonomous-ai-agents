import unittest
from agent import Agent
from memory import AgentMemory
from workflow import MultiAgentWorkflow


class MockLLM:
    def chat(self, messages):
        return "Mock AI response"


class TestAgentFramework(unittest.TestCase):

    def test_memory(self):
        memory = AgentMemory()
        memory.add("user", "Hello")
        self.assertEqual(len(memory.get()), 1)

    def test_memory_limit(self):
        memory = AgentMemory(2)
        for i in range(5):
            memory.add("user", str(i))
        self.assertEqual(len(memory.get()), 2)

    def test_clear_memory(self):
        memory = AgentMemory()
        memory.add("user", "Hello")
        memory.clear()
        self.assertEqual(memory.get(), [])

    def test_agent(self):
        agent = Agent("Test", "Assistant", MockLLM())
        self.assertEqual(agent.run("Hello"), "Mock AI response")

    def test_empty_task(self):
        agent = Agent("Test", "Assistant", MockLLM())
        with self.assertRaises(ValueError):
            agent.run("")

    def test_workflow(self):
        agents = [
            Agent("Planner", "Plan tasks", MockLLM()),
            Agent("Reviewer", "Review tasks", MockLLM())
        ]

        result = MultiAgentWorkflow(agents).run("Build an app")
        self.assertEqual(len(result["history"]), 2)
        self.assertEqual(result["result"], "Mock AI response")


if __name__ == "__main__":
    unittest.main()
