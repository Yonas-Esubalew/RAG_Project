
# ============================================================
# LangSmith Setup and Observability Configuration
# LangChain + Ollama + LangSmith
# ============================================================

import os
from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import ChatOllama

from langsmith import traceable


# ============================================================
# 1. ENVIRONMENT CONFIGURATION
# ============================================================

load_dotenv()

os.environ["LANGSMITH_TRACING"] = "true"

os.environ["LANGSMITH_PROJECT"] = os.getenv(
    "LANGSMITH_PROJECT",
    "multi_agent_research"
)

if not os.getenv("LANGSMITH_API_KEY"):
    raise ValueError("LANGSMITH_API_KEY is missing from your .env file")


# ============================================================
# 2. INITIALIZE LLM
# ============================================================

def get_llm():

    return ChatOllama(
        model="llama3.2:1b",
        temperature=0.7
    )


# ============================================================
# 3. BASIC TRACING
# ============================================================

@traceable(
    name="basic_chaining",
    run_type="chain"
)
def demo_basic_chaining(topic: str):

    llm = get_llm()

    prompt = ChatPromptTemplate.from_template(
        "Explain {topic} in one sentence."
    )

    chain = prompt | llm | StrOutputParser()

    result = chain.invoke({
        "topic": topic
    })

    print("\n========== BASIC CHAINING ==========")
    print(f"Input: {topic}")
    print(f"Output: {result}")

    return result


# ============================================================
# 4. NAMED TRACING WITH TAGS
# ============================================================

@traceable(
    name="named_tracing_demo",
    run_type="chain",
    tags=["production", "summarization"],
    metadata={
        "version": "1.0",
        "environment": "development"
    }
)
def demo_named_tracing(text: str):

    llm = get_llm()

    prompt = ChatPromptTemplate.from_template(
        "Summarize the following text: {text}"
    )

    chain = prompt | llm | StrOutputParser()

    result = chain.invoke({
        "text": text
    })

    print("\n========== NAMED TRACING ==========")
    print(f"Input: {text}")
    print(f"Output: {result}")

    return result


# ============================================================
# 5. TRACING WITH DYNAMIC METADATA
# ============================================================

@traceable(
    name="trace_with_metadata",
    run_type="chain",
    tags=["user-interaction"]
)
def demo_trace_with_metadata(
    user_id: str,
    request_type: str
):

    llm = get_llm()

    prompt = ChatPromptTemplate.from_template(
        "You are a helpful AI assistant. "
        "Respond to this message: {message}"
    )

    chain = prompt | llm | StrOutputParser()

    result = chain.invoke({
        "message": f"Hello! This is a {request_type} request."
    })

    print("\n========== DYNAMIC METADATA ==========")
    print(f"User ID: {user_id}")
    print(f"Request Type: {request_type}")
    print(f"Output: {result}")

    return result


# ============================================================
# 6. MAIN EXECUTION
# ============================================================

if __name__ == "__main__":

    print("\nStarting LangSmith Observability Demo...")

    # Demo 1: Basic tracing
    demo_basic_chaining(
        topic="Machine Learning"
    )

    # Demo 2: Named tracing with tags
    demo_named_tracing(
        text=(
            "LangSmith is a powerful tool for "
            "observability in LLM applications."
        )
    )

    # Demo 3: Dynamic metadata
    demo_trace_with_metadata(
        user_id="12345",
        request_type="greeting",
        langsmith_extra={
            "metadata": {
                "user_id": "12345",
                "request_type": "greeting",
                "environment": "development"
            },
            "tags": [
                "user-interaction",
                "metadata-demo"
            ]
        }
    )

    print("\nAll tracing demonstrations completed!")
    print("Check your LangSmith dashboard for trace details.")
