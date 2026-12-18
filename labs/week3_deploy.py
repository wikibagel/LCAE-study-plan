"""Week 3 (Deploy): call a running deployment and exercise its objects.

Exam focus: graph / deployment / revision / assistant / thread / run, secrets,
authn vs authz, storage durability, multi-region.

Steps:
  1. Local test:   uv run langgraph dev      (serves agent/graph.py via langgraph.json)
  2. Deploy:       push the repo and create a deployment in LangSmith (follow the course)
  3. Put the URL in LANGGRAPH_URL, then:  uv run python labs/week3_deploy.py
"""

import asyncio
import os

from dotenv import load_dotenv
from langgraph_sdk import get_client

load_dotenv()


async def main():
    client = get_client(
        url=os.getenv("LANGGRAPH_URL", "http://127.0.0.1:2024"),
        api_key=os.getenv("LANGSMITH_API_KEY"),
    )
    assistant = (await client.assistants.search())[0]  # an assistant = graph + configuration
    thread = await client.threads.create()  # a thread = persisted conversation state
    async for chunk in client.runs.stream(  # a run = one execution on a thread
        thread["thread_id"],
        assistant["assistant_id"],
        input={"messages": [{"role": "user", "content": "How long does shipping take?"}]},
        stream_mode="values",
    ):
        if chunk.event == "values" and chunk.data.get("messages"):
            print(chunk.data["messages"][-1]["content"])

    # Exercises (write answers in notes/week3.md):
    # 1. Define graph, deployment, revision, assistant, thread, run in one line each.
    # 2. Where do secrets live for a deployment, and why not in langgraph.json?
    # 3. Authentication vs authorization: which one decides who can read a given thread?
    # 4. What happens to thread state if the deployment restarts? (storage durability)


if __name__ == "__main__":
    asyncio.run(main())
