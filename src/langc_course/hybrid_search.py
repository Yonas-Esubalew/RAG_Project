from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_experimental.text_splitter import SemanticChunker
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_community.retrievers import BM25Retriever
from langchain_core.documents import Document
from langchain_classic.retrievers import EnsembleRetriever
import os
from dotenv import load_dotenv
load_dotenv()

embedding_model = OllamaEmbeddings(
    model="nomic-embed-text"
)


documents = [
    Document(page_content="What is machine learning?", metadata={"source": "doc1"}),
    Document(page_content="What is deep learning?", metadata={"source": "doc2"}),
    Document(page_content="What is reinforcement learning?", metadata={"source": "doc3"}),
    Document(page_content="What is natural language processing?", metadata={"source": "doc4"}),
    Document(page_content="What is computer vision?", metadata={"source": "doc5"}),

]

print(f"Loaded {len(documents)} documents.")
print(f"First document: {documents[3].page_content}")


vector_store = Chroma.from_documents(
    documents=documents,
    embedding=embedding_model,
    persist_directory="./chroma_db",
    collection_name="learning_docs",
)

vector_retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3},
)

print("Vector store created and retriever initialized.")


bm25_retriever = BM25Retriever.from_documents(
    documents=documents,
    k=3,
)

print("BM25 retriever initialized.")


ensemble_retriever = EnsembleRetriever(
    retrievers=[vector_retriever, bm25_retriever],
    weights=[0.5, 0.5],
)

print("Ensemble retriever initialized.")



text_query = [
    "What is machine learning?",
    "What is deep learning?",
    "What is reinforcement learning?",
    "What is natural language processing?",
    "What is computer vision?",
]


def test_query(query, name , retriever):
    results = retriever.invoke(query)
    print(f"\n{name} - Query: {query}")
    for i, doc in enumerate(results):
        preview = doc.page_content[:100] + "..." if len(doc.page_content) > 100 else doc.page_content
        print(f"Result {i + 1}: {preview} (Source: {doc.metadata['source']})")
        print(f"Result {i + 1}: {doc.page_content} (Source: {doc.metadata['source']})")
    return results    
    








