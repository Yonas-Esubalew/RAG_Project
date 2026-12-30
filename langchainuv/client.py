import asyncio
import sys
from pathlib import Path

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_ollama import ChatOllama

load_dotenv()

MATH_SERVER = Path(__file__).parent / "mathserver.py"

async def main():
    client = MultiServerMCPClient(
        {
            "Math": {
                "command": sys.executable,  # same Python as the client
                "args": [str(MATH_SERVER)],
                "transport": "stdio",
            },
            "Weather": {
                "url": "http://localhost:8000/mcp",
                "transport": "streamable_http",
            },
        }
    )

    tools = await client.get_tools()
    model = ChatOllama(model="llama3.2:1b", temperature=0)
    agent = create_agent(model, tools)

    for question in [
        "What is the square root of 16?",
        "What is the weather like in New York City today?",
    ]:
        response = await agent.ainvoke(
            {"messages": [{"role": "user", "content": question}]}
        )
        print(response["messages"][-1].content)

asyncio.run(main())