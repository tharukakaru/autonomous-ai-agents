import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from storage import PersistentMemory
from autonomous_agent import AutonomousAgent


class MockClient:
    def chat(self, messages):
        return '{"tool":"calculator","args":{"a":6,"b":7,"operation":"multiply"}}'


class TestAutonomousAgent(unittest.TestCase):

    def test_persistent_memory(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "test.db"

            PersistentMemory(path).save("Test", "Result")

            records = PersistentMemory(path).history()

            self.assertEqual(records[0]["result"], "Result")

    def test_automatic_tool_execution(self):
        with TemporaryDirectory() as directory:
            memory = PersistentMemory(
                Path(directory) / "test.db"
            )

            agent = AutonomousAgent(MockClient(), memory)

            result = agent.run("Multiply six by seven")

            self.assertEqual(result["result"], 42)
            self.assertEqual(result["tool"], "calculator")

    def test_empty_task(self):
        with TemporaryDirectory() as directory:
            memory = PersistentMemory(
                Path(directory) / "test.db"
            )

            agent = AutonomousAgent(MockClient(), memory)

            with self.assertRaises(ValueError):
                agent.run("")


if __name__ == "__main__":
    unittest.main()
