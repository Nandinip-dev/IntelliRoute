from intelliroute.core.complexity_estimator import estimate_complexity
from intelliroute.routing.route_planner import select_route
from intelliroute.llm.llm_engine import generate_response
from intelliroute.tools.calculator_tool import calculate
from intelliroute.rag.retriever import retrieve_documents
from intelliroute.verification.confidence_checker import estimate_confidence
from intelliroute.verification.escalation_engine import generate_with_escalation


print("===================================")
print("       INTELLIROUTE SYSTEM")
print("     Smart AI Query Router")
print("===================================")


while True:

    question = input("\nEnter your question (or type exit): ")

    if question.lower().strip() == "exit":
        print("Thank you for using IntelliRoute!")
        break

    # Phase 1: Complexity Estimation
    complexity_result = estimate_complexity(question)

    # Phase 2: Dynamic Route Selection
    route_result = select_route(complexity_result, question)
    selected_route = route_result["route"]

    print("\n----- COMPLEXITY RESULT -----")
    print("Complexity:", complexity_result["complexity"])
    print("Score:", complexity_result["score"])

    print("\n----- REQUIREMENTS -----")
    print("RAG Required:", route_result["requirements"]["requires_rag"])
    print("Tool Required:", route_result["requirements"]["requires_tool"])

    print("\n----- SELECTED EXECUTION ROUTE -----")
    print(" -> ".join(selected_route))

    calculation_context = None
    rag_context = None
    rag_failed = False

    try:

        # Phase 5: RAG Document Retrieval
        if "rag" in selected_route:

            print("\n----- RAG DOCUMENT RETRIEVAL -----")

            retrieved_chunks = retrieve_documents(
                question,
                top_k=3
            )

            if retrieved_chunks:

                rag_context = "\n\n".join(
                    chunk["text"]
                    for chunk in retrieved_chunks
                )

                print("Retrieved chunks:", len(retrieved_chunks))
                print("Document context retrieved successfully!")

            else:
                print("No relevant information found in the document.")
                rag_failed = True

        # Phase 4: Calculator Execution
        if "calculator" in selected_route:

            print("\n----- CALCULATOR EXECUTION -----")

            calculation_result = calculate(question)

            if calculation_result["success"]:

                print("Operation:", calculation_result["operation"])
                print("Calculated Result:", calculation_result["result"])

                calculation_context = (
                    f"Operation: {calculation_result['operation']}\n"
                    f"Verified result: {calculation_result['result']}"
                )

            else:
                print("Calculator Error:", calculation_result["error"])

        # Stop if RAG retrieval failed
        if rag_failed:

            print(
                "\nCannot generate a document-based answer because "
                "no relevant document information was retrieved."
            )

        else:

            # Phase 3: LLM Response Generation
            print("\n----- GENERATING AI RESPONSE -----")

            answer = generate_response(
                question,
                calculation_context=calculation_context,
                rag_context=rag_context
            )

            print("\n----- AI RESPONSE -----")
            print(answer)

            # Phase 6: Confidence Estimation
            confidence_result = estimate_confidence(answer)

            print("\n----- CONFIDENCE RESULT -----")
            print("Confidence:", confidence_result["confidence"], "%")
            print("Level:", confidence_result["level"])
            print("Decision:", confidence_result["decision"])

            # Phase 6: Verification and Automatic Escalation
            if confidence_result["decision"] != "Accept":

                print("\n----- AI RESPONSE VERIFICATION -----")

                escalation_result = generate_with_escalation(
                    question=question,
                    initial_answer=answer,
                    context=rag_context,
                    calculation_context=calculation_context
                )

                answer = escalation_result["answer"]

                print("\n----- FINAL ESCALATION RESULT -----")
                print("Final Answer:")
                print(answer)

                print(
                    "Final Confidence:",
                    escalation_result["confidence"]["confidence"],
                    "%"
                )

                print("Status:", escalation_result["status"])
                print("Retry Count:", escalation_result["retry_count"])

            else:

                print("\nAnswer accepted based on confidence estimation.")

    except Exception as error:

        print("\nError while processing the question:", error)

    print("\n--------------------------------")
