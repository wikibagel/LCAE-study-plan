"""Week 2 (Test): dataset, code evaluator, LLM-as-judge, experiment.

Exam focus: code vs LLM-as-judge, online vs offline evaluators, reading experiments,
evaluator alignment, growing a dataset. Needs LANGSMITH_API_KEY.
Run:  uv run python labs/week2_test.py
"""

from langchain.agents import create_agent
from langsmith import Client, evaluate

from common import SYSTEM_PROMPT, get_model, search_faq

DATASET = "support-faq-eval"
EXAMPLES = [
    ("How long does a refund take?", "5 business days"),
    ("How long does shipping take?", "3 to 5 business days"),
    ("How do I reset my password?", "Forgot password"),
    ("What is your return address on Mars?", "escalate"),
]

client = Client()
agent = create_agent(get_model(), tools=[search_faq], system_prompt=SYSTEM_PROMPT)


def ensure_dataset():
    if client.has_dataset(dataset_name=DATASET):
        return
    ds = client.create_dataset(DATASET, description="Support FAQ questions with expected key phrases")
    client.create_examples(
        dataset_id=ds.id,
        inputs=[{"question": q} for q, _ in EXAMPLES],
        outputs=[{"expected": e} for _, e in EXAMPLES],
    )


def target(inputs: dict) -> dict:
    result = agent.invoke({"messages": [{"role": "user", "content": inputs["question"]}]})
    return {"answer": result["messages"][-1].content}


def contains_expected(outputs: dict, reference_outputs: dict) -> bool:
    """Code-based evaluator: cheap, deterministic, good for exact facts."""
    return reference_outputs["expected"].lower() in outputs["answer"].lower()


def helpful_judge(inputs: dict, outputs: dict) -> bool:
    """LLM-as-judge evaluator: for fuzzy qualities. Align it against human labels."""
    verdict = get_model().invoke(
        "Answer YES or NO only. Is this a polite, on-topic support answer?\n"
        f"Question: {inputs['question']}\nAnswer: {outputs['answer']}"
    )
    return "YES" in verdict.content.upper()


if __name__ == "__main__":
    ensure_dataset()
    results = evaluate(
        target,
        data=DATASET,
        evaluators=[contains_expected, helpful_judge],
        experiment_prefix="faq-baseline",
        max_concurrency=2,
    )
    print(results)

    # Exercises (write answers in notes/week2.md):
    # 1. Change the system prompt, rerun with a new experiment_prefix, compare in the LangSmith UI.
    # 2. Add a failing production trace to the dataset (client.create_example_from_run).
    # 3. Which of these two evaluators would you run online, on live traffic, and why?
