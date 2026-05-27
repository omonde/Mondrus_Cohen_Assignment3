from typing import Optional
from pydantic import BaseModel, Field


class CategoryFilterInput(BaseModel):
    """Input schema for tools that optionally filter by category."""

    category: Optional[str] = Field(
        default=None,
        description="Customer service category to filter by, for example ORDER, SHIPPING, REFUND, ACCOUNT, FEEDBACK.",
    )


class CountRowsInput(BaseModel):
    """Input schema for counting rows by optional category and/or intent."""

    category: Optional[str] = Field(
        default=None,
        description="Optional customer service category filter.",
    )
    intent: Optional[str] = Field(
        default=None,
        description="Optional intent filter, for example cancel_order or get_refund.",
    )


class ShowExamplesInput(BaseModel):
    """Input schema for returning dataset examples."""

    category: Optional[str] = Field(
        default=None,
        description="Optional category filter.",
    )
    intent: Optional[str] = Field(
        default=None,
        description="Optional intent filter.",
    )
    n: int = Field(
        default=3,
        ge=1,
        le=20,
        description="Number of examples to return. Must be between 1 and 20.",
    )


class SearchQueriesInput(BaseModel):
    """Input schema for keyword search over customer instructions."""

    text: str = Field(
        description="Keyword or phrase to search for in customer instructions.",
    )
    n: int = Field(
        default=5,
        ge=1,
        le=20,
        description="Number of matching examples to return.",
    )


class SummarizeSubsetInput(BaseModel):
    """Input schema for summarizing a subset of the dataset."""

    category: Optional[str] = Field(
        default=None,
        description="Optional category to summarize.",
    )
    intent: Optional[str] = Field(
        default=None,
        description="Optional intent to summarize.",
    )
    n: int = Field(
        default=30,
        ge=5,
        le=100,
        description="Number of rows to sample for summarization.",
    )

class IntentDistributionInput(BaseModel):
    """Input schema for intent distribution by category."""

    category: str = Field(
        description="Customer service category whose intent distribution should be returned, for example ACCOUNT, ORDER, REFUND.",
    )