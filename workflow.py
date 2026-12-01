class MultiAgentWorkflow:
    def __init__(self, agents):
        if not agents:
            raise ValueError("At least one agent is required")

        self.agents = agents

    def run(self, task):
        result = task
        history = []

        for agent in self.agents:
            result = agent.run(
                f"Original task: {task}\n"
                f"Previous output: {result}"
            )

            history.append({
                "agent": agent.name,
                "output": result
            })

        return {
            "result": result,
            "history": history
        }
