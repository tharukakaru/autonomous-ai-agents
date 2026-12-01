import unittest
from tools import default_registry, calculator
from planner import TaskPlanner


class MockPlanner:
    def chat(self, messages):
        return '["Collect requirements", "Build prototype"]'


class TestTools(unittest.TestCase):

    def test_calculator(self):
        self.assertEqual(calculator(5, 3, "add"), 8)

    def test_invalid_operation(self):
        with self.assertRaises(ValueError):
            calculator(5, 3, "unknown")

    def test_text_analysis(self):
        result = default_registry().execute(
            "analyze_text", text="Hello world"
        )
        self.assertEqual(result["words"], 2)

    def test_unknown_tool(self):
        with self.assertRaises(ValueError):
            default_registry().execute("unknown")

    def test_planner(self):
        planner = TaskPlanner(MockPlanner())
        self.assertEqual(len(planner.plan("Build an app")), 2)


if __name__ == "__main__":
    unittest.main()
