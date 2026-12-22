
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_experimental.text_splitter import SemanticChunker

from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

import os
from dotenv import load_dotenv

load_dotenv()


# ==================================================
# 1. Initialize Embedding Model
# ==================================================

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)


# ==================================================
# 2. Documents
# ==================================================

documents = '''

# Authentication guide

# OAuth2 Authentication
to authenticate with OAuth2, you need to obtain an access token from the authorization server. This token is then included in the HTTP headers of your requests to access protected resources.
and use it to make authenticated requests to the API.

# API Key Authentication
API key authentication involves including a unique API key in the request headers or query parameters. This key is provided by the API provider and is used to identify and authorize the client making the request.

# JWT Authentication
JSON Web Token (JWT) authentication involves generating a token that contains claims about the user or client. This token is signed and can be verified by the server to ensure its authenticity. The client includes the JWT in the request headers to access protected resources.

# Basic Authentication
Basic authentication involves sending a username and password in the HTTP headers of the request. The server verifies the credentials and grants access to the requested resources if they are valid.

# Digest Authentication
Digest authentication is a more secure form of authentication that involves hashing the credentials before sending them over the network. The server verifies the hashed credentials and grants access to the requested resources if they match.

# SAML Authentication
Security Assertion Markup Language (SAML) authentication is a single sign-on (SSO) protocol that allows users to authenticate with one identity provider and access multiple applications or services. It involves exchanging XML-based authentication assertions between the identity provider and the service provider.

'''


# ==================================================
# 3. Recursive Character Text Splitter
# ==================================================

recursive_splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20,
    separators=["\n\n", "\n", " ", ""]
)

recursive_chunks = recursive_splitter.split_text(documents)

print("\n========== RECURSIVE CHUNKING ==========")

print(f"Total Recursive Chunks: {len(recursive_chunks)}")

for i, chunk in enumerate(recursive_chunks):

    print(f"\nChunk {i + 1}: {chunk}")
    print(f"Chunk {i + 1} Length: {len(chunk)}")


# ==================================================
# 4. Semantic Chunker
# ==================================================

if __name__ == "__main__":

    semantic_splitter = SemanticChunker(
        embeddings=embeddings,
        breakpoint_threshold_type="percentile",
        breakpoint_threshold_amount=95
    )

    semantic_chunks = semantic_splitter.split_text(documents)

    print("\n========== SEMANTIC CHUNKING ==========")

    print(f"Total Semantic Chunks: {len(semantic_chunks)}")

    for i, chunk in enumerate(semantic_chunks):

        print(f"\nChunk {i + 1}: {chunk}")
        print(f"Chunk {i + 1} Length: {len(chunk)}")


    # ==================================================
    # 5. Compare Results
    # ==================================================

    print("\n========== CHUNKING COMPARISON ==========")

    print(f"Recursive Chunks: {len(recursive_chunks)}")
    print(f"Semantic Chunks: {len(semantic_chunks)}")


recursive_vectorstore = Chroma.from_texts(
    texts=recursive_chunks,
    embedding=embeddings,
    persist_directory="chroma_recursive"
)

semantic_vectorstore = Chroma.from_texts(
    texts=semantic_chunks,
    embedding=embeddings,
    persist_directory="chroma_semantic"
)

test_query = [
    "What is OAuth2 authentication?",
    "How does API key authentication work?",
    "Explain JWT authentication.",
    "What is basic authentication?",
    "Describe digest authentication.",
    "What is SAML authentication?"
]

def test_retrieval(vectorstore, query, name):
    results = vectorstore.similarity_search(query, k=1)
    return results[0].page_content if results else "No relevant chunk found."

print("\n========== RETRIEVAL TEST ==========")

for query in test_query:
    print(f"\nQuery: {query}")
    print(f"Recursive Result: {test_retrieval(recursive_vectorstore, query, 'Recursive')}")
    print(f"Semantic Result: {test_retrieval(semantic_vectorstore, query, 'Semantic')}")

    