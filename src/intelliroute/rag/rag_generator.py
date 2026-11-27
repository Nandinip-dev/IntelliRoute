from intelliroute.rag.retriever import retrieve_documents
from intelliroute.llm.llm_engine import generate_response


def generate_rag_answer(question):

    print("\nRetrieving relevant documents...")

    retrieved_chunks = retrieve_documents(
        question,
        top_k=3
    )

    if not retrieved_chunks:
        return "No relevant information was found in the document."

    # Combine retrieved chunks into one context
    rag_context = "\n\n".join(
        chunk["text"]
        for chunk in retrieved_chunks
    )

    print("Retrieved chunks:", len(retrieved_chunks))

    print("\nGenerating answer using Llama 3.2...")

    answer = generate_response(
        question,
        rag_context=rag_context
    )

    return answer


if __name__ == "__main__":

    question = input(
        "\nAsk a question about your document: "
    )

    answer = generate_rag_answer(question)

    print("\n----- RAG GENERATED ANSWER -----")
    print(answer)

    print("\nRAG answer generation completed!")
