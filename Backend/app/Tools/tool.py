import logging
from langchain_core.tools import tool
from langchain_community.tools.tavily_search import TavilySearchResults
from app.configuration import settings

logger = logging.getLogger(__name__)

search_tool = TavilySearchResults(
    max_results=5 ,
    tavily_api_key=settings.tavily_api_key,
)

@tool
def calculator(expression: str) -> str:
    """
    Calculate a mathematical expression.
    """

    logger.info(
        "Calculator tool called | expression=%s",
        expression
    )

    try:

        result = eval(
            expression,
            {
                "__builtins__": {}
            },
            {}
        )

        logger.info(
            "Calculation completed successfully"
        )

        return str(result)

    except Exception as exc:

        logger.exception(
            "Calculator failed"
        )

        return f"Calculation failed: {str(exc)}"

tools= [
    calculator,search_tool
]