from intelliroute.llm.llm_engine import generate_response
from intelliroute.verification.confidence_checker import estimate_confidence
from intelliroute.verification.response_verifier import verify_response


def generate_with_escalation(
    question,
    initial_answer,
    context=None,
    calculation_context=None
):

    answer = initial_answer

    # Verify the initial answer
    print("\n----- INITIAL VERIFICATION -----")

    verification = verify_response(
        question,
        answer,
        context=context
    )

    print(verification)

    confidence = estimate_confidence(answer)

    if "STATUS: PASS" in verification.upper():

        return {
            "answer": answer,
            "confidence": confidence,
            "verification": verification,
            "status": "Accepted",
            "retry_count": 0
        }

    # Verification failed: retry once
    print("\n----- ESCALATION: RETRYING ANSWER -----")

    retry_prompt = f"""
The previous answer did not pass verification.

Original Question:
{question}

Previous Answer:
{answer}

Verification Feedback:
{verification}

Generate an improved answer.
Use the available context carefully.
Do not invent unsupported information.
"""

    improved_answer = generate_response(
        retry_prompt,
        calculation_context=calculation_context,
        rag_context=context
    )

    print("\nImproved Answer:")
    print(improved_answer)

    improved_confidence = estimate_confidence(
        improved_answer
    )

    # Verify the improved answer
    print("\n----- RETRY VERIFICATION -----")

    retry_verification = verify_response(
        question,
        improved_answer,
        context=context
    )

    print(retry_verification)

    if "STATUS: PASS" in retry_verification.upper():
        final_status = "Accepted after retry"
    else:
        final_status = "Needs manual review"

    return {
        "answer": improved_answer,
        "confidence": improved_confidence,
        "verification": retry_verification,
        "status": final_status,
        "retry_count": 1
    }
