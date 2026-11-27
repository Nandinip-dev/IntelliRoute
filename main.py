
from complexity_estimator import estimate_complexity
from route_planner import select_route
from llm_engine import generate_response
from calculator_tool import calculate
from retriever import retrieve_documents


print("===================================")
print("       INTELLIROUTE SYSTEM")
print("     Smart AI Query Router")
print("===================================")

while True:

    question = input("\nEnter your question (or type exit): ")

    if question.lower() == "exit":
        print("Thank you for using IntelliRoute!")
        break

    # Phase 1: Complexity estimation
    complexity_result = estimate_complexity(question)

    # Phase 2: Route selection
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

    # Phase 5: RAG execution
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

    # Phase 4: Calculator execution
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

    # Phase 3 and Phase 5: LLM response generation
    print("\n----- GENERATING AI RESPONSE -----")

    if rag_failed:
        print("Cannot generate a document-based answer because "
              "no relevant document information was retrieved.")

    else:

        try:

            answer = generate_response(
                question,
                calculation_context=calculation_context,
                rag_context=rag_context
            )

            print("\n----- AI RESPONSE -----")
            print(answer)

        except Exception as error:
            print("\nError while generating response:", error)

    print("\n--------------------------------")
