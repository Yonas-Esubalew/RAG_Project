import chromadb
chroma_client = chromadb.Client()

collection_name = "test_collection"

collection = chroma_client.get_or_create_collection(collection_name)


documents = [
    {
        "id": "doc1",
        "content": "This is the content of document 1.",
        "metadata": {"source": "source1.txt"},
    },
    {
        "id": "doc2",
        "content": "this thing is incredible and horrible.",
        "metadata": {"source": "source2.txt"},
    },
    {
        "id": "doc3",
        "content": "hello world.",
        "metadata": {"source": "source3.txt"},
    },
]   

for doc in documents:
    collection.upsert(
        documents=[doc["content"]],
        ids=[doc["id"]],
    )

query_text = "horrible and incredible"


results = collection.query(
    query_texts=[query_text],
    n_results=1,
)

print(results)