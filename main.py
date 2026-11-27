
from complexity_estimator import estimate_complexity
from route_planner import select_route
from llm_engine import generate_response
from calculator_tool import calculate


print("===================================")
print("       INTELLIROUTE SYSTEM")
print("     Smart AI Query Router")
print("===================================")

while True:

    question = input("\nEnter your question (or type exit): ")

    if question.lower() == "exit":
        print("Thank you for using IntelliRoute!")
        break

    # Phase 1: Complexity Estimation
    complexity_result = estimate_complexity(question)

    # Phase 2: Route Selection
    route_result = select_route(
        complexity_result,
        question
    )

    selected_route = route_result["route"]

    print("\n----- COMPLEXITY RESULT -----")
    print("Complexity:", complexity_result["complexity"])
    print("Score:", complexity_result["score"])

    print("\n----- REQUIREMENTS -----")
    print("RAG Required:",
          route_result["requirements"]["requires_rag"])
    print("Tool Required:",
          route_result["requirements"]["requires_tool"])

    print("\n----- SELECTED EXECUTION ROUTE -----")
    print(" -> ".join(selected_route))

    # Phase 4: Calculator Tool Execution
    calculation_context = None

    if "calculator" in selected_route:

        print("\n----- CALCULATOR EXECUTION -----")

        calculation_result = calculate(question)

        if calculation_result["success"]:

            print("Operation:",
                  calculation_result["operation"])

            print("Calculated Result:",
                  calculation_result["result"])

            calculation_context = (
                f"Operation: {calculation_result['operation']}\n"
                f"Verified result: {calculation_result['result']}"
            )

        else:
            print("Calculator Error:",
                  calculation_result["error"])

    # Phase 3: LLM Response Generation
    print("\n----- GENERATING AI RESPONSE -----")

    try:

        answer = generate_response(
            question,
            calculation_context
        )

        print("\n----- AI RESPONSE -----")
        print(answer)

    except Exception as error:

        print("\nError while generating response:", error)

    print("\n--------------------------------")
