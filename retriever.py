
import chromadb

from embedding_engine import generate_embeddings


# Connect to the existing database
client = chromadb.PersistentClient(
    path="rag_storage"
)

collection = client.get_or_create_collection(
    name="intelliroute_documents"
)


def retrieve_documents(question, top_k=3):

    # Convert the question into an embedding
    question_embedding = generate_embeddings(
        [question]
    )

    # Search for the most relevant chunks
    results = collection.query(
        query_embeddings=question_embedding.tolist(),
        n_results=min(top_k, collection.count())
    )

    retrieved_chunks = []

    if results["documents"]:
        for index, document in enumerate(results["documents"][0]):

            retrieved_chunks.append({
                "text": document,
                "metadata": results["metadatas"][0][index],
                "distance": results["distances"][0][index]
            })

    return retrieved_chunks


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
