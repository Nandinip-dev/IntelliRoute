
import ollama


def generate_response(question):

    print("\nConnecting to Ollama...")

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    answer = response["message"]["content"]

    return answer
if __name__ == "__main__":

    question = "Explain Artificial Intelligence in simple language."

    answer = generate_response(question)

    print("\n----- AI RESPONSE -----")
    print(answer)