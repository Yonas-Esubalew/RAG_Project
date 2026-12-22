from langchain_ollama import ChatOllama, OllamaEmbeddings
import numpy

from dotenv import load_dotenv
load_dotenv()

# Ollama embedding model
embedding_model = OllamaEmbeddings(
    model="nomic-embed-text"
)

def basic_embedding():
    text = "what is machine learning?"

    embedding = embedding_model.embed_query(text)

    print(f"vector dimension: {len(embedding)}")
    print(f"vector norm: {numpy.linalg.norm(embedding)}")
    print(f"first 5 elements: {embedding[:5]}")

if __name__ == "__main__":
    basic_embedding()

def batch_embedding():
    texts = [
        "what is machine learning?",
        "what is deep learning?",
        "what is reinforcement learning?",
    ]

    embeddings = embedding_model.embed_documents(texts)

    print(f"number of embeddings: {len(embeddings)}")
    print(f"vector dimension: {len(embeddings[0])}")
    print(f"vector norm of first embedding: {numpy.linalg.norm(embeddings[0])}")
    print(f"first 5 elements of first embedding: {embeddings[0][:5]}")    

if __name__ == "__main__":
    batch_embedding()    


def similarity_search():
    docs = ["what is machine learning?", "what is deep learning?", "what is reinforcement learning?"]
    query = "what is deep learning?"
    doc_vectors = embedding_model.embed_documents(docs)
    query_vector = embedding_model.embed_query(query)

    # Calculate cosine similarity
    def cosine_similarity(vec1, vec2):
        return numpy.dot(vec1, vec2) / (numpy.linalg.norm(vec1) * numpy.linalg.norm(vec2))

    similarities = [cosine_similarity(query_vector, e) for e in doc_vectors]

    ranked_docs = sorted(zip(docs, similarities), key=lambda x: x[1], reverse=True)

    for doc, score in ranked_docs:
        print(f"Document: {doc}, Similarity: {score:.4f}")

    print(f"ranked by similarity: {similarities}")   
    print(f"query vector: {query_vector[:5]}")

if __name__ == "__main__":
    similarity_search()
