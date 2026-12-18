"""Week 4 (Monitor): generate traces grouped into threads, then read cost data.

Exam focus: reading traces, threads, cost attribution, user sentiment,
Online Evals vs Insights, alerting. Needs LANGSMITH_API_KEY and tracing on.
Run:  uv run python labs/week4_monitor.py
"""

import uuid

from langchain.agents import create_agent
from langsmith import Client

from common import SYSTEM_PROMPT, get_model, search_faq

agent = create_agent(get_model(), tools=[search_faq], system_prompt=SYSTEM_PROMPT)
client = Client()

CONVERSATIONS = [
    ["How long does a refund take?", "And what about shipping?"],
    ["I forgot my password", "Thanks, that worked!"],
]


def run_conversations():
    for turns in CONVERSATIONS:
        thread_id = str(uuid.uuid4())
        for text in turns:
            # thread_id in metadata groups these traces into one thread in LangSmith
            agent.invoke(
                {"messages": [{"role": "user", "content": text}]},
                config={"metadata": {"thread_id": thread_id}},
            )


def cost_summary(project: str):
    runs = client.list_runs(project_name=project, is_root=True, limit=50)
    total_tokens = total_cost = 0
    for run in runs:
        total_tokens += run.total_tokens or 0
        total_cost += float(run.total_cost or 0)
    print(f"root runs: tokens={total_tokens} cost=${total_cost:.4f}")


if __name__ == "__main__":
    import os

    run_conversations()
    cost_summary(os.getenv("LANGSMITH_PROJECT", "default"))

    # In the LangSmith UI (write findings in notes/week4.md):
    # 1. Open the Threads view and confirm the two conversations are grouped.
    # 2. Add an Online Evaluator on live traces; then run Insights over the same project.
    #    What question does each answer that the other does not?
    # 3. Create an alert (e.g. error rate or latency) and note which metric you chose.
