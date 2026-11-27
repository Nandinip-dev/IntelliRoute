
import ollama


def generate_response(
    question,
    calculation_context=None,
    rag_context=None
):

    messages = []

    if calculation_context:
        messages.append({
            "role": "system",
            "content": (
                "A calculator tool has executed the calculation. "
                "Use the exact verified result provided below. "
                "Do not change or recalculate the result.\n"
                + calculation_context
            )
        })

    if rag_context:
        messages.append({
            "role": "system",
            "content": (
                "Answer the user's question using the following "
                "retrieved document context. "
                "Do not invent document information. "
                "If the answer is not available in the context, "
                "clearly say that the document does not contain "
                "enough information.\n\n"
                "DOCUMENT CONTEXT:\n"
                + rag_context
            )
        })

    messages.append({
        "role": "user",
        "content": question
    })

    print("\nConnecting to Ollama...")

    response = ollama.chat(
        model="llama3.2",
        messages=messages
    )

    return response["message"]["content"]
