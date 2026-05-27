from src.mcp_server import (
    get_categories,
    get_count,
    get_examples,
)

print(get_categories())

print(get_count(category="REFUND"))

print(
    get_examples(
        category="SHIPPING",
        n=2,
    )
)