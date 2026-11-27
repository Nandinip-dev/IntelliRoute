
from complexity_estimator import estimate_complexity


print("===================================")
print("       INTELLIROUTE SYSTEM")
print("     Smart AI Query Router")
print("===================================")

while True:

    question = input("\nEnter your question (or type exit): ")

    if question.lower() == "exit":
        print("Thank you for using IntelliRoute!")
        break

    result = estimate_complexity(question)

    print("\n----- COMPLEXITY RESULT -----")

    print("Question:", question)

    print("Complexity:", result["complexity"])

    print("Complexity Score:", result["score"])

    print("-----------------------------")
