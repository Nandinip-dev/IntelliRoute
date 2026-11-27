
def detect_requirements(question):

    question = question.lower()

    rag_keywords = [
        "pdf",
        "document",
        "uploaded file",
        "my notes",
        "from my file",
        "from my notes"
    ]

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

    requirements = detect_requirements(question)

    complexity = complexity_result["complexity"]

    route = []

    # Add document retrieval if required
    if requirements["requires_rag"]:
        route.append("rag")

    # Add calculator if required
    if requirements["requires_tool"]:
        route.append("calculator")

    # Select LLM based on complexity
    if complexity == "Easy":
        route.append("fast_llm")

    elif complexity == "Medium":
        route.append("medium_llm")

    else:
        route.append("advanced_llm")
        route.append("verifier")

    return {
        "route": route,
        "requirements": requirements,
        "complexity": complexity
    }
