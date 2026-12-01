import streamlit as st

from autonomous_agent import AutonomousAgent
from storage import PersistentMemory
from planner import TaskPlanner
from agent import Agent
from workflow import MultiAgentWorkflow

st.set_page_config(
    page_title="Autonomous AI Agents",
    layout="wide"
)

st.title("Autonomous AI Agents")
st.caption("Local agentic AI powered by Ollama")

mode = st.sidebar.selectbox(
    "Execution Mode",
    ["Automatic Tool Selection", "Task Planning", "Multi-Agent Workflow"]
)

task = st.text_area(
    "Enter your task",
    placeholder="Calculate 25 multiplied by 12"
)

if st.button("Execute Task", type="primary"):
    if not task.strip():
        st.warning("Enter a task first.")
    else:
        try:
            with st.spinner("Executing..."):
                if mode == "Automatic Tool Selection":
                    result = AutonomousAgent().run(task)
                elif mode == "Task Planning":
                    result = TaskPlanner().plan(task)
                else:
                    workflow = MultiAgentWorkflow([
                        Agent("Planner", "Create a concise plan."),
                        Agent("Reviewer", "Review and improve the plan.")
                    ])
                    result = workflow.run(task)

            st.subheader("Result")
            st.json(result)

        except Exception as exc:
            st.error(str(exc))

st.divider()
st.subheader("Saved Tool Execution History")

for item in PersistentMemory().history():
    with st.expander(item["task"]):
        st.code(item["result"], language="json")
        st.caption(item["created_at"])
