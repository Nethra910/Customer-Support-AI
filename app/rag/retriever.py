from app.rag.vector_store import collection
from app.rag.embeddings import generate_single_embedding

def retrieve_documents(query, top_k=4):

    if not query or not query.strip():
        raise ValueError("Query cannot be empty")
    if collection.count() == 0:
        raise ValueError(
            "ChromaDB collection is empty. Run vector_store.py first."
        )
    query_embedding = generate_single_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    retrieved_documents = []

    for index in range(len(results["documents"][0])):
        retrieved_documents.append({
            "text": results["documents"][0][index],
            "source": results["metadatas"][0][index]["source"],
            "page": results["metadatas"][0][index]["page"],
            "chunk_id": results["metadatas"][0][index]["chunk_id"],
            "distance": results["distances"][0][index]
        })
    return retrieved_documents

if __name__ == "__main__":
    question = "Can I get a refund for a damaged product?"
    documents = retrieve_documents(question)
    
    for index, document in enumerate(documents, start=1):
        print(f"\nResult {index}")
        print("Source:", document["source"])
        print("Page:", document["page"])
        print("Distance:", document["distance"])
        print("Content:", document["text"][:300])
    
    