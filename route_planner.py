
def detect_requirements(question):

    question = question.lower()

    # Check whether document retrieval is needed
    rag_keywords = [
        "pdf",
        "document",
        "uploaded file",
        "my notes",
        "from my file"
    ]

    # Check whether a tool is needed
    tool_keywords = [
        "calculate",
        "percentage",
        "multiply",
        "divide",
        "addition",
        "subtract"
    ]

    requires_rag = any(
        word in question for word in rag_keywords
    )

    requires_tool = any(
        word in question for word in tool_keywords
    )

    return {
        "requires_rag": requires_rag,
        "requires_tool": requires_tool
    }

def select_route(complexity_result, question):

    # Detect required components
    requirements = detect_requirements(question)

    complexity = complexity_result["complexity"]

    # Route 1: Easy questions
    if complexity == "Easy":

        route = ["fast_llm"]

    # Route 2: Medium questions
    elif complexity == "Medium":

        route = []

        if requirements["requires_rag"]:
            route.append("rag")

        if requirements["requires_tool"]:
            route.append("calculator")

        route.append("medium_llm")

    # Route 3: Difficult questions
    else:

        route = []

        if requirements["requires_rag"]:
            route.append("rag")

        if requirements["requires_tool"]:
            route.append("calculator")

        route.append("advanced_llm")
        route.append("verifier")

    return {
        "route": route,
        "requirements": requirements,
        "complexity": complexity
    }
