from dotenv import load_dotenv
load_dotenv()

load_dotenv()

from importlib.metadata import version

core_version = version("langchain-core")
lg_version = version("langgraph")

from langchain_ollama import ChatOllama


print(f"langchain-core version: {core_version}")
print(f"langgraph version: {lg_version}")


def main():

    llm = ChatOllama(model="llama3.2:1b", temperature=0)
    response = llm.invoke("say 'set up complete' in 1 word")
    print(f"Response from ChatOllama: {response}")

    print("Setup complete.")
main()