
def estimate_complexity(question):

    question = question.lower()

    # Keywords for difficult questions
    difficult_keywords = [
        "compare",
        "analyze",
        "analyse",
        "evaluate",
        "verify",
        "architecture",
        "multiple",
        "difference between"
    ]

    # Keywords for medium questions
    medium_keywords = [
        "calculate",
        "explain with example",
        "with example",
        "how does",
        "steps",
        "process",
        "working"
    ]

    # Check difficult questions first
    for word in difficult_keywords:
        if word in question:
            return {
                "complexity": "Difficult",
                "score": 8
            }

    # Check medium questions
    for word in medium_keywords:
        if word in question:
            return {
                "complexity": "Medium",
                "score": 5
            }

    # Default classification
    return {
        "complexity": "Easy",
        "score": 2
    }
