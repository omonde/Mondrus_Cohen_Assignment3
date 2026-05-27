import argparse

from src.agent import run_agent


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Customer Service Data Analyst Agent"
    )
    parser.add_argument(
        "--session",
        default="default",
        help="Session ID for persistent conversation memory.",
    )

    args = parser.parse_args()

    print("\nCustomer Service Data Analyst Agent")
    print(f"Session: {args.session}")

    print("\nYou can ask things like:")
    print("- What categories exist in the dataset?")
    print("- How many refund requests did we get?")
    print("- Show me 3 examples from the SHIPPING category")
    print("- Summarize the FEEDBACK category")
    print("- What is the distribution of intents in the ACCOUNT category?")
    print("- Show me examples of cancel_order requests")
    print("- Show me 3 more   (after a previous request)")

    print("\nType 'exit' or 'quit' to stop.\n")

    while True:
        user_query = input("You: ").strip()

        if user_query.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        result = run_agent(
            user_query=user_query,
            session_id=args.session,
        )

        print("\n--- Router ---")
        print(f"Type: {result['query_type']}")
        print(f"Reason: {result['router_reason']}")

        print("\n--- Answer ---")
        print(result["answer"])
        print()


if __name__ == "__main__":
    main()