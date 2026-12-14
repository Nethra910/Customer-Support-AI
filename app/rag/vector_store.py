from pathlib import Path
import chromadb
from app.rag.embeddings import generate_embeddings 

BASE_DIR = Path(__file__).resolve().parents[2]
# print(f"BASE_DIR: {BASE_DIR}")

CHROMA_PATH = BASE_DIR / "chroma_db"

client = chromadb.PersistentClient(path=str(CHROMA_PATH))

collection = client.get_or_create_collection(
    name="customer_support_policies",
    metadata={"hnsw:space": "cosine"}
)

def store_chunks(chunks):
    if not chunks:
        print("No chunks available to store.")
        return
    texts = [chunk["text"] for chunk in chunks]
    embeddings = generate_embeddings(texts)
    sources = set(chunk["source"] for chunk in chunks)

    for source in sources:
        collection.delete(
            where={"source": source}
        )

    ids = [
        f"{chunk['source']}_page_{chunk['page']}_chunk_{chunk['chunk_id']}"
        for chunk in chunks
    ]

    # Store everything in ChromaDB
    collection.upsert(
        ids=ids,
        documents=texts,
        embeddings=embeddings.tolist(),
        metadatas=[
            {
                "source": chunk["source"],
                "page": chunk["page"],
                "chunk_id": chunk["chunk_id"]
            }
            for chunk in chunks
        ]
    )

    print("\nChunks successfully stored in ChromaDB!")
    print("Total records in collection:", collection.count())


if __name__ == "__main__":
    from app.rag.ingest import load_pdfs
    from app.rag.chunking import create_chunks

    documents = load_pdfs()
    chunks = create_chunks(documents)
    store_chunks(chunks)





