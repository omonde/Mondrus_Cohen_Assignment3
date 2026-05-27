from typing import Literal
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI

from src.config import settings


QueryType = Literal[
    "structured",
    "unstructured",
    "out_of_scope",
]


class RouterDecision(BaseModel):
    """Decision made by the query router."""

    query_type: QueryType = Field(
        description="Type of user query: structured, unstructured, or out_of_scope.",
    )
    reason: str = Field(
        description="Brief reason for the classification.",
    )


router_llm = ChatOpenAI(
    model=settings.router_model,
    api_key=settings.nebius_api_key,
    base_url=settings.nebius_base_url,
    temperature=0,
)


structured_router = router_llm.with_structured_output(RouterDecision)


def route_query(user_query: str) -> RouterDecision:
    """
    Classify a user query before tool selection.

    Structured queries ask for concrete counts, categories, examples,
    distributions, or filters.

    Unstructured queries ask for summaries, patterns, explanations,
    or typical responses based on the dataset.

    Out-of-scope queries are unrelated to the Bitext customer service dataset.
    """

    prompt = f"""
You are a router for a customer service dataset analysis agent.

The dataset contains customer support records with these columns:
- flags
- instruction
- category
- intent
- response

Allowed topics:
- categories
- intents
- counts
- distributions
- examples
- customer instructions
- agent responses
- summaries of dataset subsets

Classify the user query as exactly one of:

structured:
Concrete dataset questions requiring counts, lists, filters, distributions, or examples.

unstructured:
Open-ended dataset questions requiring summarization or qualitative explanation.

out_of_scope:
Anything unrelated to analyzing this dataset.
Do not classify general customer service advice, news, poems, politics, or CRM recommendations as in scope.

User query:
{user_query}
"""

    return structured_router.invoke(prompt)