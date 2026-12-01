from agent import Agent
from workflow import MultiAgentWorkflow

planner = Agent(
    "Planner",
    "Create concise and practical task plans."
)

reviewer = Agent(
    "Reviewer",
    "Review plans, identify weaknesses and improve them."
)

workflow = MultiAgentWorkflow([planner, reviewer])

result = workflow.run(
    "Create a three-step plan for building a Python AI application."
)

for step in result["history"]:
    print("\nAGENT:", step["agent"])
    print(step["output"])

print("\nFINAL RESULT:")
print(result["result"])
