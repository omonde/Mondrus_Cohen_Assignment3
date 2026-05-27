from src.tools import *

print("\nCATEGORIES:")
print(list_categories.invoke({}))

print("\nCOUNT CANCEL ORDER:")
print(
    count_rows.invoke(
        {"intent": "cancel_order"}
    )
)

print("\nEXAMPLES FROM ORDER:")
print(
    show_examples.invoke(
        {"category": "ORDER", "n": 2}
    )
)

print("\nACCOUNT INTENT DISTRIBUTION:")
print(
    intent_distribution.invoke(
        {"category": "ACCOUNT"}
    )
)

print("\nSUMMARY SAMPLE FROM FEEDBACK:")
result = summarize_subset.invoke(
    {
        "category": "FEEDBACK",
        "n": 5,
    }
)

print(result)