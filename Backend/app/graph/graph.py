import logging
from langchain_core.messages import (SystemMessage ,HumanMessage )
from langgraph.graph import (
    StateGraph , START ,END
)
from langgraph.prebuilt import (
    ToolNode, tools_condition
)
from app.configuration import settings
from app.graph.state import ResearchState
from app.Tools.tool import tools
from app.Groq.llm import get_Groqllm
from app.Prompts.summaries_prompt import prompt
from app.Prompts.system_prompt import content

logger=logging.getLogger(__name__)

llm = get_Groqllm()
llm_with_tool=llm.bind_tools(tools)

def reseach_agent(state:ResearchState):
    logger.info("Research Agent started")
    try:
        system_message=SystemMessage(
            content=content
        )
        message=[
            system_message ,
            *state["messages"]
        ]

        response=llm_with_tool.invoke(message)
        logger.info("Research Agent completed")
        return{
            "messages":[response]
        }
    except Exception:
        logger.exception(
            "Research agent failed"
        )
        raise


tool_node=ToolNode(tools)

def summarize_research(state: ResearchState):

    logger.info("Summarization started")

    try:

        research_messages = []

        for message in state["messages"]:

            message_content = getattr(
                message,
                "content",
                None
            )

            if message_content:

                # Handle string content
                if isinstance(message_content, str):
                    research_messages.append(
                        message_content
                    )

                # Handle structured content
                else:
                    research_messages.append(
                        str(message_content)
                    )

        research_data = "\n\n".join(
            research_messages
        )

        logger.info(
            "Research data length: %d",
            len(research_data)
        )

        final_prompt = f"""
{prompt}

========================
RESEARCH DATA
========================

{research_data}

========================
END RESEARCH DATA
========================

Generate the final research analysis.
"""

        response = llm.invoke(
            [
                HumanMessage(
                    content=final_prompt
                )
            ]
        )

        logger.info(
            "Summarization completed"
        )

        return {
            "summary": response.content,
            "research_data": research_data
        }

    except Exception:

        logger.exception(
            "Summarization failed"
        )

        raise
logger.info("Building research graph")

builder=StateGraph(ResearchState)

builder.add_node("research_agent",reseach_agent)
builder.add_node("tools",tool_node)
builder.add_node("summarize",summarize_research)
builder.add_edge(START,"research_agent")
builder.add_conditional_edges(
    "research_agent",
    tools_condition,
    {
        "tools": "tools",
        "__end__": "summarize",
    }
)
builder.add_edge("tools","research_agent")
builder.add_edge("summarize",END)

graph=builder.compile()

logger.info("Research graph compiled successfully")
