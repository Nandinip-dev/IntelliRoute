
import chromadb

from intelliroute.rag.document_loader import load_document
from intelliroute.rag.text_chunker import create_chunks
from intelliroute.rag.embedding_engine import generate_embeddings


# Create a persistent ChromaDB database
client = chromadb.PersistentClient(
    path="rag_storage"
)

# Create or access a collection
collection = client.get_or_create_collection(
    name="intelliroute_documents"
)


# Function to access the ChromaDB collection
def get_collection():
    return collection


# Function to store document chunks and embeddings
def store_chunks(chunks, embeddings):

    ids = [
        f"chunk_{index}"
        for index in range(len(chunks))
    ]

    texts = [
        chunk["text"]
        for chunk in chunks
    ]

    metadatas = [
        {
            "page": chunk["page"],
            "source": "python_notes.txt"
        }
        for chunk in chunks
    ]

    collection.upsert(
        ids=ids,
        documents=texts,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )

    return len(chunks)


# Run this file directly to store documents
if __name__ == "__main__":

    print("\nLoading document...")

    documents = load_document(
        "data/python_notes.txt"
    )

    print("Creating text chunks...")

    chunks = create_chunks(documents)

    print("Generating embeddings...")

    texts = [
        chunk["text"]
        for chunk in chunks
    ]

    embeddings = generate_embeddings(texts)

    print("Storing data in ChromaDB...")

    total = store_chunks(chunks, embeddings)

    print("\n----- CHROMADB STORAGE RESULT -----")
    print("Total chunks stored:", total)
    print("Collection name:", collection.name)
    print("Database location: rag_storage")

    print("\nStored records:", collection.count())

    print("\nEmbeddings stored successfully!")
