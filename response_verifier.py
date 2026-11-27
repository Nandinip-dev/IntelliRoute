
import ollama


def verify_response(question, answer, context=None):

    if context:
        reference = context
        instruction = (
            "Check whether the answer is supported by the "
            "provided document context."
        )

    else:
        reference = "No reference document provided."
        instruction = (
            "Check whether the answer is relevant, logically "
            "consistent, and appears factually reliable."
        )

    prompt = f"""
You are an AI response verifier.

{instruction}

User Question:
{question}

Reference Context:
{reference}

AI Generated Answer:
{answer}

Evaluate the answer.

Return your result in this format:

Status: PASS or FAIL
Reason: Brief explanation
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


if __name__ == "__main__":

    question = "What is inheritance in Python?"

    context = """
    Inheritance is an OOP concept in which one class
    acquires the properties and methods of another class.
    """

    answer = """
    Inheritance allows one class to acquire properties
    and methods from another class. It supports code reuse.
    """

    result = verify_response(
        question,
        answer,
        context
    )

    print("\n----- AI VERIFICATION RESULT -----")
    print(result)
