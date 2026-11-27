
from intelliroute.rag.embedding_engine import generate_embeddings
from intelliroute.rag.vector_store import get_collection


# Function to retrieve relevant document chunks
def retrieve_documents(question, top_k=3):

    # Connect to the existing ChromaDB collection
    collection = get_collection()

    # Check whether documents are available
    total_documents = collection.count()

    if total_documents == 0:
        print("No documents available in the vector database.")
        return []

    # Convert the question into an embedding
    question_embedding = generate_embeddings(
        [question]
    )

    # Search for the most relevant chunks
    results = collection.query(
        query_embeddings=question_embedding.tolist(),
        n_results=min(top_k, total_documents)
    )

    retrieved_chunks = []

    if results["documents"] and results["documents"][0]:

        for index, document in enumerate(results["documents"][0]):

            retrieved_chunks.append({
                "text": document,
                "metadata": results["metadatas"][0][index],
                "distance": results["distances"][0][index]
            })

    return retrieved_chunks


# Test document retrieval independently
if __name__ == "__main__":

    question = input(
        "\nEnter your question about the document: "
    )

    results = retrieve_documents(question)

    print("\n----- RETRIEVAL RESULT -----")
    print("Question:", question)
    print("Retrieved chunks:", len(results))

    for index, result in enumerate(results, start=1):

        print(f"\nChunk {index}")
        print("Page:", result["metadata"]["page"])
        print("Distance:", result["distance"])
        print("Content:")
        print(result["text"])

    print("\nDocument retrieval completed!")
