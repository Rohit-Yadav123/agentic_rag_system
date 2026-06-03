from langchain_core.tools import tool

@tool
def calculator(expression: str) -> str:
    """
    Useful for mathematical calculations.
    """

    try:
        result = eval(expression)

        return str(result)

    except Exception as e:

        return str(e)