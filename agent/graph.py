"""Week 3 (Deploy): the graph LangSmith Deployment serves. langgraph.json points at `graph`."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "labs"))

from langchain.agents import create_agent  # noqa: E402

from common import SYSTEM_PROMPT, get_model, search_faq  # noqa: E402

graph = create_agent(get_model(), tools=[search_faq], system_prompt=SYSTEM_PROMPT, name="faq")
