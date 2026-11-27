
from complexity_estimator import estimate_complexity
from route_planner import select_route
from llm_engine import generate_response


print("===================================")
print("       INTELLIROUTE SYSTEM")
print("     Smart AI Query Router")
print("===================================")

while True:

    question = input("\nEnter your question (or type exit): ")

    if question.lower() == "exit":
        print("Thank you for using IntelliRoute!")
        break

    # Phase 1: Estimate Complexity
    complexity_result = estimate_complexity(question)

    # Phase 2: Select Execution Route
    route_result = select_route(
        complexity_result,
        question
    )

    print("\n----- COMPLEXITY RESULT -----")
    print("Complexity:", complexity_result["complexity"])
    print("Score:", complexity_result["score"])

    print("\n----- REQUIREMENTS -----")
    print("RAG Required:",
          route_result["requirements"]["requires_rag"])
    print("Tool Required:",
          route_result["requirements"]["requires_tool"])

    print("\n----- SELECTED EXECUTION ROUTE -----")
    print(" -> ".join(route_result["route"]))

    # Phase 3: Generate AI Response
    print("\n----- GENERATING AI RESPONSE -----")

    try:
        answer = generate_response(question)

        print("\n----- AI RESPONSE -----")
        print(answer)

    except Exception as error:
        print("\nError while generating response:", error)

    print("\n-----------------------------")
