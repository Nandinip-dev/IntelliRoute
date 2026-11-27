
import ollama


def generate_response(question, calculation_context=None):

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


if __name__ == "__main__":

    question = "Explain Artificial Intelligence in simple language."

    answer = generate_response(question)

    print("\n----- AI RESPONSE -----")
    print(answer)
