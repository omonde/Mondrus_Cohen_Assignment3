from src.router import route_query

queries = [
    "What categories exist in the dataset?",
    "How many refund requests did we get?",
    "Show me 5 examples of the SHIPPING category.",
    "Summarize how agents respond to complaint intents.",
    "Show me examples of people wanting their money back.",
    "What is the distribution of intents in the ACCOUNT category?",
    "What's the best CRM software for handling complaints?",
    "Who is the president of France?",
]

for query in queries:
    decision = route_query(query)
    print("\nQUERY:", query)
    print("TYPE:", decision.query_type)
    print("REASON:", decision.reason)