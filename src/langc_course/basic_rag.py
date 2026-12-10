
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import ChatOllama, OllamaEmbeddings
import pydantic
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from pydantic import BaseModel, Field
from typing import List, Optional
from dotenv import load_dotenv
import tempfile


load_dotenv()


# Ollama embedding model
embedding_model = OllamaEmbeddings(
    model="nomic-embed-text"
)


# Load your CV PDF
PDF_PATH = "/home/yonas/Langc-Course/src/docs/Yonas_Esubalew__CV .pdf"


def create_kb():

    # Load PDF documents
    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()

    print(f"Loaded {len(documents)} pages from your CV.")

    # Split documents into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=100,
    )

    chunks = splitter.split_documents(documents)

    print(f"Created {len(chunks)} chunks from your CV.")

    # Create vector store
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory="./chroma_db",
        collection_name="yonas_cv",
    )

    return vector_store


def demo_basic_rag():

    vector_store = create_kb()

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 4}
    )

    llm = ChatOllama(
        model="llama3.2:1b",
        temperature=0.1,
    )

    prompt = ChatPromptTemplate.from_template(
        """
        You are a CV question-answering assistant.

        Answer the question using ONLY the information
        provided in the retrieved CV context.

        Rules:
        1. Do not invent or assume any information.
        2. Do not use outside knowledge.
        3. If the answer is not available in the context,
           say: "I could not find this information in your CV."
        4. Give clear and accurate answers.
        5. If possible, mention the relevant experience,
           skills, dates, or qualifications.
        6. If the question asks for multiple details,
           include all relevant details found in the context.

        CV CONTEXT:
        {context}

        QUESTION:
        {question}

        ANSWER:
        """
    )

    def format_docs(docs):
        return "\n\n".join(
            f"Page {doc.metadata.get('page', 'Unknown') + 1}:\n"
            f"{doc.page_content}"
            for doc in docs
        )

    rag_chain = (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough()
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    # Ask questions interactively
    while True:

        question = input("\nAsk a question about your CV (or type 'exit'): ")

        if question.lower().strip() in ["exit", "quit"]:
            print("Goodbye!")
            break

        if not question.strip():
            continue

        answer = rag_chain.invoke(question)

        print("\nAnswer:")
        print(answer)


if __name__ == "__main__":
    demo_basic_rag()
