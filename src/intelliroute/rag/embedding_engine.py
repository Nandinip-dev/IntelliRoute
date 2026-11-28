from intelliroute.rag.document_loader import load_document
from intelliroute.rag.text_chunker import create_chunks
from sentence_transformers import SentenceTransformer


# Load the embedding model
print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(texts):
    """
    Convert a list of text chunks into numerical vectors.
    """

    embeddings = model.encode(
        texts,
        convert_to_numpy=True
    )

    return embeddings


if __name__ == "__main__":

    from intelliroute.rag.document_loader import load_document
    from intelliroute.rag.text_chunker import create_chunks

    documents = load_document("data/python_notes.txt")

    chunks = create_chunks(documents)

    texts = [chunk["text"] for chunk in chunks]

    embeddings = generate_embeddings(texts)

    print("\n----- EMBEDDING GENERATION RESULT -----")
    print("Total chunks:", len(texts))
    print("Total embeddings:", len(embeddings))
    print("Vector dimensions:", len(embeddings[0]))

    print("\nFirst embedding:")
    print(embeddings[0])

    print("\nEmbedding generation completed successfully!")
