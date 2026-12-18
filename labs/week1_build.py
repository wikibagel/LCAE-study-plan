"""Week 1 (Build): the same task with create_agent and with deepagents.

Exam focus: create_agent vs deepagents, middleware, context engineering,
AGENTS.md / SKILL.md, sandboxing. Run:  uv run python labs/week1_build.py
"""

from deepagents import create_deep_agent
from langchain.agents import create_agent
from langchain.agents.middleware import (
    SummarizationMiddleware,
    ToolCallLimitMiddleware,
    dynamic_prompt,
)

from common import SYSTEM_PROMPT, get_model, search_faq

QUESTION = {"messages": [{"role": "user", "content": "How long does a refund take?"}]}


@dynamic_prompt
def prompt_with_context(request):
    """Middleware hook: build the system prompt per model call (context engineering)."""
    return SYSTEM_PROMPT + " Keep answers under two sentences."


def make_basic_agent():
    return create_agent(
        model=get_model(),
        tools=[search_faq],
        middleware=[
            prompt_with_context,
            ToolCallLimitMiddleware(run_limit=3),  # guardrail on tool calls per run
            SummarizationMiddleware(  # long-running context: compact old turns
                model=get_model(), trigger=("messages", 30), keep=("messages", 10)
            ),
        ],
        name="faq-basic",
    )


def make_deep_agent():
    # deepagents adds planning, a virtual filesystem, subagents and skills/memory on top.
    return create_deep_agent(
        model=get_model(),
        tools=[search_faq],
        system_prompt=SYSTEM_PROMPT,
        # memory=["/AGENTS.md"],     # load AGENTS.md as always-on context
        # skills=["/skills/"],       # folder of SKILL.md skills (progressive disclosure)
        name="faq-deep",
    )


if __name__ == "__main__":
    for make in (make_basic_agent, make_deep_agent):
        result = make().invoke(QUESTION)
        print(f"--- {make.__name__} ---")
        print(result["messages"][-1].content)

    # Exercises (write answers in notes/week1.md):
    # 1. Which tools does the deep agent get that the basic agent does not? Print the tool names.
    # 2. Add an AGENTS.md and a skills/ folder with one SKILL.md; load them via memory= / skills=.
    # 3. When is a sandbox backend needed? Find it in docs.langchain.com.
