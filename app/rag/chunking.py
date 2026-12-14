
def split_text(text, chunk_size=700, chunk_overlap=100):
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be non-negative and smaller than chunk_size"
        )

    chunks = []
    start = 0
    text_length = len(text)
    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        start += chunk_size - chunk_overlap
    return chunks


def create_chunks(documents):

    all_chunks = []
    for document in documents:
        text_chunks = split_text(document["text"])
        for index, chunk_text in enumerate(text_chunks):
            all_chunks.append({
                "source": document["source"],
                "page": document["page"],
                "chunk_id": index,
                "text": chunk_text
            })
    return all_chunks

"""
if __name__ == "__main__":

    from app.rag.ingest import load_pdfs

    documents = load_pdfs()
    chunks = create_chunks(documents)

    print("\nChunking completed!")

    print(f"Total pages: {len(documents)}")
    print(f"Total chunks: {len(chunks)}")

    for chunk in chunks[:5]:

        print("\n-------------------------")
        print(f"Source: {chunk['source']}")
        print(f"Page: {chunk['page']}")
        print(f"Chunk ID: {chunk['chunk_id']}")
        print(f"Text: {chunk['text'][:200]}")
"""

