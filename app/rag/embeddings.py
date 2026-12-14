from app.config.configuration import MODEL_NAME
from sentence_transformers import SentenceTransformer

model = SentenceTransformer(MODEL_NAME)

def generate_embeddings(texts):
    if not texts:
        return []
    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        convert_to_numpy=True
    )
    return embeddings


def generate_single_embedding(text):
    embedding = generate_embeddings([text])
    return embedding[0]

"""

if __name__ == "__main__":
    sample_texts = [
        "Customers can return products within 30 days.",
        "Refunds are processed after the returned product is inspected.",
        "Products are shipped within five business days."
    ]
    # embeddings = generate_embeddings(sample_texts)
    embeddings = generate_single_embedding("Customers can return products within 30 days.")
    print("Embedding shape:", embeddings.shape)
"""
