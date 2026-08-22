def calculator(expression: str) -> str:
    """
    Evaluate a basic mathematical expression.
    """

    try:
        allowed_characters = (
            "0123456789+-*/().% "
        )

        if any(
            character not in allowed_characters
            for character in expression
        ):
            return "Invalid mathematical expression."

        result = eval(
            expression,
            {"__builtins__": {}},
            {}
        )

        return str(result)

    except Exception:
        return "Unable to calculate the expression."