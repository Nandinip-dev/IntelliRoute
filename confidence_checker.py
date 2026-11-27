
def estimate_confidence(answer):

    answer = answer.strip().lower()

    # Check whether the AI generated an answer
    if not answer:
        return {
            "confidence": 0,
            "level": "Low",
            "decision": "Retry"
        }

    uncertain_phrases = [
        "i don't know",
        "i am not sure",
        "i cannot determine",
        "not enough information",
        "insufficient information"
    ]

    # Check for uncertainty in the answer
    for phrase in uncertain_phrases:

        if phrase in answer:

            return {
                "confidence": 30,
                "level": "Low",
                "decision": "Verify"
            }

    # Basic heuristic score based on answer length
    if len(answer) < 30:
        confidence = 50

    elif len(answer) < 100:
        confidence = 70

    else:
        confidence = 85

    if confidence >= 70:
        level = "High"
        decision = "Accept"

    else:
        level = "Medium"
        decision = "Verify"

    return {
        "confidence": confidence,
        "level": level,
        "decision": decision
    }


if __name__ == "__main__":

    test_answer = input(
        "\nEnter an AI answer to evaluate: "
    )

    result = estimate_confidence(test_answer)

    print("\n----- CONFIDENCE RESULT -----")
    print("Confidence:", result["confidence"], "%")
    print("Confidence Level:", result["level"])
    print("Decision:", result["decision"])
