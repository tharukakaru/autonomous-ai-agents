import json
from agent import Agent


class TaskPlanner:
    def __init__(self, client=None):
        self.agent = Agent(
            "Planner",
            "Return a JSON array of 1 to 5 short actionable steps. "
            "Each item must be a string. Return only JSON.",
            client
        )

    def plan(self, task):
        response = self.agent.run(task).strip()

        if response.startswith("```"):
            response = response.split("\n", 1)[1]
            response = response.rsplit("```", 1)[0].strip()

        steps = json.loads(response)

        if not isinstance(steps, list):
            raise ValueError("Expected a list of steps")

        if not 1 <= len(steps) <= 5:
            raise ValueError("Invalid number of steps")

        if not all(isinstance(s, str) and s.strip() for s in steps):
            raise ValueError("Invalid task step")

        return steps
