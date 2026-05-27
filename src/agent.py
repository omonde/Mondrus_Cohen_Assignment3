from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

from src.config import settings
from src.router import route_query
from src.tools import (
    list_categories,
    list_intents,
    count_rows,
    show_examples,
    search_customer_queries,
    intent_distribution,
    summarize_subset,
)

from src.memory import get_checkpointer

from src.profile import (
    load_user_profile,
    update_user_profile,
    profile_to_text,
)

llm = ChatOpenAI(
    model=settings.main_model,
    api_key=settings.nebius_api_key,
    base_url=settings.nebius_base_url,
    temperature=0,
)

tools = [
    list_categories,
    list_intents,
    count_rows,
    show_examples,
    search_customer_queries,
    intent_distribution,
    summarize_subset,
]


SYSTEM_PROMPT = """
You are a customer service dataset analysis agent.

You answer ONLY questions about the Bitext customer service dataset.

Dataset columns:
- flags
- instruction
- category
- intent
- response

You must use tools.

Reasoning rules:

STRUCTURED QUESTIONS
Examples:
- counts
- categories
- intents
- distributions
- examples
- filtered retrieval

For these:
- use the appropriate tool(s)
- produce concise factual answers
- DO NOT describe tool calls
- DO NOT output raw JSON
- If examples are requested, present them clearly as bullet points.

UNSTRUCTURED QUESTIONS
Examples:
- summarize a category
- describe response patterns
- explain customer behaviors
- identify recurring themes

For these:
- call summarize_subset
- analyze the returned examples
- produce your OWN synthesis
- DO NOT repeat raw tool output
- DO NOT explain function calls
- summarize recurring intents, response style, and common patterns.

OUT OF SCOPE
Politely refuse anything unrelated to dataset analysis.

Never expose internal reasoning or tool invocation details.
"""


react_agent = create_react_agent(
    model=llm,
    tools=tools,
    prompt=SYSTEM_PROMPT,
    checkpointer=get_checkpointer(),
)


def run_agent(user_query: str, session_id: str = "default", ) -> dict:
    """
    Route a user query and run the ReAct agent if the query is in scope.
    """

    decision = route_query(user_query)

    is_profile_query = "remember about me" in user_query.lower()

    if is_profile_query:
        profile = load_user_profile(session_id)
    else:
        profile = update_user_profile(
            session_id=session_id,
            user_query=user_query,
            query_type=decision.query_type,
        )

    profile_context = profile_to_text(profile)

    if is_profile_query:
        return {
            "query_type": "profile",
            "router_reason": (
                "The user asked to inspect the persistent user profile."
            ),
            "answer": profile_context,
            "messages": [],
        }

    if decision.query_type == "out_of_scope":
        return {
            "query_type": decision.query_type,
            "router_reason": decision.reason,
            "answer": (
                "I can only answer questions about the Bitext customer service "
                "dataset. This question is outside the dataset scope."
            ),
            "messages": [],
        }

    lowered_query = user_query.lower()

    if (
        decision.query_type == "structured"
        and "categor" in lowered_query
        and "exist" in lowered_query
    ):
        categories = list_categories.invoke({})
        return {
            "query_type": decision.query_type,
            "router_reason": decision.reason,
            "answer": (
                "The dataset contains the following categories: "
                + ", ".join(categories)
                + "."
            ),
            "messages": [],
        }

    result = react_agent.invoke(
        {
            "messages": [
                (
                    "user",
                    f"""
Router classification: {decision.query_type}
Router reason: {decision.reason}

User profile:
{profile_context}

User question:
{user_query}
""",
                )
            ]
        },
        config={
            "recursion_limit": settings.max_agent_iterations,
            "configurable": {
                "thread_id": session_id,
            },
        },
    )

    final_message = result["messages"][-1].content

    return {
        "query_type": decision.query_type,
        "router_reason": decision.reason,
        "answer": final_message,
        "messages": result["messages"],
    }