from fastmcp import FastMCP

from src.tools import (
    list_categories,
    count_rows,
    show_examples,
)

mcp = FastMCP("Customer Service Dataset MCP")


def get_categories():
    """Return dataset categories."""
    return list_categories.invoke({})


def get_count(
    category: str | None = None,
    intent: str | None = None,
):
    """Count dataset rows with optional filters."""
    return count_rows.invoke(
        {
            "category": category,
            "intent": intent,
        }
    )


def get_examples(
    n: int = 3,
    category: str | None = None,
    intent: str | None = None,
):
    """Show dataset examples."""
    return show_examples.invoke(
        {
            "n": n,
            "category": category,
            "intent": intent,
        }
    )


@mcp.tool
def categories():
    """Return dataset categories."""
    return get_categories()


@mcp.tool
def count(
    category: str | None = None,
    intent: str | None = None,
):
    """Count dataset rows with optional filters."""
    return get_count(category=category, intent=intent)


@mcp.tool
def examples(
    n: int = 3,
    category: str | None = None,
    intent: str | None = None,
):
    """Show dataset examples."""
    return get_examples(
        n=n,
        category=category,
        intent=intent,
    )


if __name__ == "__main__":
    mcp.run()