import pandas as pd
from langchain.tools import tool

from src.data_loader import dataset_loader
from src.schemas import (
    CategoryFilterInput,
    CountRowsInput,
    ShowExamplesInput,
    SearchQueriesInput,
    IntentDistributionInput,
    SummarizeSubsetInput,
)

df = dataset_loader.get_dataframe()


@tool(
    args_schema=CategoryFilterInput,
)
def list_categories(category: str | None = None) -> list[str]:
    """
    Return all customer service categories present in the dataset.
    Use this tool when the user asks what categories exist.
    """

    return sorted(df["category"].unique().tolist())


@tool(
    args_schema=CategoryFilterInput,
)
def list_intents(category: str | None = None) -> list[str]:
    """
    Return intents in the dataset.
    If a category is provided, only return intents within that category.
    """

    filtered = df.copy()

    if category:
        filtered = filtered[
            filtered["category"].str.upper() == category.upper()
        ]

    return sorted(filtered["intent"].unique().tolist())


@tool(
    args_schema=CountRowsInput,
)
def count_rows(
    category: str | None = None,
    intent: str | None = None,
) -> int:
    """
    Count dataset rows after applying optional category and/or intent filters.
    Use for questions like:
    'How many refund requests?'
    'How many ACCOUNT examples exist?'
    """

    filtered = df.copy()

    if category:
        filtered = filtered[
            filtered["category"].str.upper() == category.upper()
        ]

    if intent:
        filtered = filtered[
            filtered["intent"].str.lower() == intent.lower()
        ]

    return int(len(filtered))


@tool(
    args_schema=ShowExamplesInput,
)
def show_examples(
    category: str | None = None,
    intent: str | None = None,
    n: int = 3,
) -> list[dict]:
    """
    Return example customer requests and responses from the dataset.
    Use when the user asks for examples.
    """

    filtered = df.copy()

    if category:
        filtered = filtered[
            filtered["category"].str.upper() == category.upper()
        ]

    if intent:
        filtered = filtered[
            filtered["intent"].str.lower() == intent.lower()
        ]

    rows = filtered.head(n)

    return rows[
        ["instruction", "category", "intent", "response"]
    ].to_dict(orient="records")


@tool(
    args_schema=SearchQueriesInput,
)
def search_customer_queries(
    text: str,
    n: int = 5,
) -> list[dict]:
    """
    Search customer instructions using keyword matching.
    Use for vague requests like:
    'people wanting money back'
    'complaint examples'
    """

    filtered = df[
        df["instruction"].str.contains(
            text,
            case=False,
            na=False,
        )
    ]

    rows = filtered.head(n)

    return rows[
        ["instruction", "category", "intent"]
    ].to_dict(orient="records")

@tool(
    args_schema=IntentDistributionInput,
)
def intent_distribution(category: str) -> dict[str, int]:
    """
    Return the distribution of intents within one customer service category.
    Use for questions like:
    'What is the distribution of intents in the ACCOUNT category?'
    """

    filtered = df[
        df["category"].str.upper() == category.upper()
    ]

    distribution = (
        filtered["intent"]
        .value_counts()
        .sort_values(ascending=False)
        .to_dict()
    )

    return {
        str(intent): int(count)
        for intent, count in distribution.items()
    }

@tool(
    args_schema=SummarizeSubsetInput,
)
def summarize_subset(
    category: str | None = None,
    intent: str | None = None,
    n: int = 30,
) -> dict:
    """
    Return a compact sample of customer instructions and agent responses
    for summarization by the language model.

    Use this tool for open-ended questions such as:
    'Summarize the FEEDBACK category'
    or
    'How do agents respond to cancellation requests?'
    """

    filtered = df.copy()

    if category:
        filtered = filtered[
            filtered["category"].str.upper() == category.upper()
        ]

    if intent:
        filtered = filtered[
            filtered["intent"].str.lower() == intent.lower()
        ]

    sample = filtered.head(n)

    examples = sample[
        ["instruction", "category", "intent", "response"]
    ].to_dict(orient="records")

    return {
        "row_count": int(len(filtered)),
        "sample_size": int(len(sample)),
        "examples": examples,
    }