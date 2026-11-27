
import ast
import operator
import re
import math


# Allowed mathematical operators
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow
}


def safe_calculate(expression):
    """
    Evaluates mathematical expressions
    without using Python eval().
    """

    if len(expression) > 100:
        raise ValueError("Expression is too long.")

    tree = ast.parse(expression, mode="eval")

    def evaluate(node):

        # Handle numbers
        if isinstance(node, ast.Constant):
            if type(node.value) not in (int, float):
                raise ValueError("Only numbers are allowed.")

            return node.value

        # Handle addition, subtraction, multiplication, etc.
        elif isinstance(node, ast.BinOp):

            operator_type = type(node.op)

            if operator_type not in OPERATORS:
                raise ValueError("Operator not allowed.")

            left = evaluate(node.left)
            right = evaluate(node.right)

            # Restrict very large exponent calculations
            if isinstance(node.op, ast.Pow) and abs(right) > 10:
                raise ValueError("Exponent is too large.")

            result = OPERATORS[operator_type](left, right)

            if not math.isfinite(result) or abs(result) > 1e100:
                raise ValueError("Result is too large.")

            return result

        # Handle negative numbers
        elif isinstance(node, ast.UnaryOp):

            value = evaluate(node.operand)

            if isinstance(node.op, ast.USub):
                return -value

            elif isinstance(node.op, ast.UAdd):
                return value

            raise ValueError("Unary operator not allowed.")

        else:
            raise ValueError("Invalid mathematical expression.")

    return evaluate(tree.body)


def calculate(question):

    question = question.lower().strip()

    # Example: 25% of 800
    percentage_match = re.search(
        r"(\d+(?:\.\d+)?)\s*%\s*of\s*(-?\d+(?:\.\d+)?)",
        question
    )

    if percentage_match:

        percentage = float(percentage_match.group(1))
        number = float(percentage_match.group(2))

        result = (percentage / 100) * number

        return {
            "success": True,
            "operation": f"{percentage}% of {number}",
            "result": result
        }

    # Find a simple arithmetic expression
    expression_match = re.search(
        r"[-+]?\d+(?:\.\d+)?(?:\s*[+\-*/%]\s*[-+]?\d+(?:\.\d+)?)+",
        question
    )

    if expression_match:

        expression = expression_match.group()

        try:
            result = safe_calculate(expression)

            return {
                "success": True,
                "operation": expression,
                "result": result
            }

        except (ValueError, ZeroDivisionError, SyntaxError, OverflowError) as error:
            return {
                "success": False,
                "operation": expression,
                "error": str(error)
            }

    return {
        "success": False,
        "error": "Could not identify a supported calculation."
    }


# Test the calculator independently
if __name__ == "__main__":

    while True:

        question = input(
            "\nEnter a calculation (or type exit): "
        )

        if question.lower() == "exit":
            break

        result = calculate(question)

        print("\n----- CALCULATOR RESULT -----")
        print(result)
