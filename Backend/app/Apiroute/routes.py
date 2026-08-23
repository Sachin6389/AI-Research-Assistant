import logging
from fastapi import( APIRouter, HTTPException,status)
from langchain_core.messages import HumanMessage
from app.schemas.schema import ( ResearchRequest,ResearchResponse)
from app.graph.graph import graph


logger=logging.getLogger(__name__)

router=APIRouter(
    prefix="/api/v1" ,
    tags=["Research"]
)

@router.post(
    "/research",
    response_model=ResearchResponse,
    status_code=status.HTTP_200_OK
)
async def research(request:ResearchRequest):
    logger.info("Research request received")
    logger.info("Question:%s",request.question)

    try:
        result=graph.invoke(
            {
                "messages":[
                    HumanMessage(
                        content=request.question
                    )
                ],
                "research_data":"",
                "summary":""
            }
        )

        answer=result.get(
            "summary"
        )

        if not answer:
            logger.error(
                "Graph completed without summary"
            )

            raise HTTPException(
                status_code=500,
                detail="Research failed to generate an answer"
            )
        logger.info("Research completed successfully")

        return ResearchResponse(
            success=True,
            question=request.question ,
            answer=answer
        )
    except Exception as exc:
        logger.exception(
            "Research request failed"

        )
        raise HTTPException(
            status_code=500,
            detail="Internal research error"
        ) from exc
    

