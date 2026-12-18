"""Shared setup: one tiny support-FAQ agent reused in all four weeks."""

import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

load_dotenv()

NEBIUS_BASE_URL = "https://api.tokenfactory.nebius.com/v1/"


def get_model():
    """Nebius Token Factory if NEBIUS_API_KEY is set, else LCAE_MODEL (provider:model)."""
    if os.getenv("NEBIUS_API_KEY"):
        return ChatOpenAI(
            base_url=NEBIUS_BASE_URL,
            api_key=os.environ["NEBIUS_API_KEY"],
            model=os.environ["NEBIUS_MODEL"],
            temperature=0,
        )
    return init_chat_model(os.environ["LCAE_MODEL"], temperature=0)


FAQ = {
    "refund": "Refunds are issued to the original payment method within 5 business days of approval.",
    "shipping": "Standard shipping takes 3 to 5 business days; express takes 1 to 2.",
    "password": "Use 'Forgot password' on the sign-in page; the reset link expires in 30 minutes.",
    "warranty": "All products carry a 12-month limited warranty from the delivery date.",
}

SYSTEM_PROMPT = (
    "You are a support agent. Answer only from the FAQ via the search_faq tool. "
    "If the FAQ has no answer, say you will escalate to a human."
)


@tool
def search_faq(query: str) -> str:
    """Search the support FAQ for an answer to the customer's question."""
    q = query.lower()
    hits = [answer for key, answer in FAQ.items() if key in q]
    return "\n".join(hits) or "No FAQ entry found."
