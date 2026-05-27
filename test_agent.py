from src.agent import run_agent

queries = [
    "What categories exist in the dataset?",
    "How many refund requests did we get?",
    "Show me 3 examples from the SHIPPING category.",
    "What is the distribution of intents in the ACCOUNT category?",
    "Summarize the FEEDBACK category.",
    "Who is the president of France?",
]

for query in queries:
    print("\n" + "=" * 80)
    print("QUERY:", query)

    result = run_agent(query)

    print("\nQUERY TYPE:")
    print(result["query_type"])

    print("\nROUTER REASON:")
    print(result["router_reason"])

    print("\nANSWER:")
    print(result["answer"])