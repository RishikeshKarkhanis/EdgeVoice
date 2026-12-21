import logging

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ValidationError

from langchain_core.messages import SystemMessage, HumanMessage

from llm import llm
from schemas import CommandResponse
from prompts import system_prompt
from policy import apply_policy, clarify

logger = logging.getLogger(__name__)

app = FastAPI(title="Edge AI - Module 2")


class TranscriptRequest(BaseModel):
    language: str | None = None
    transcript: str


structured_llm = llm.with_structured_output(
    CommandResponse, method="json_schema", strict=True
)


@app.get("/")
def root():
    return {"message": "Module 2 is running", "version": "2.0"}


@app.post("/interpret", response_model=CommandResponse)
def interpret(request: TranscriptRequest):

    if not request.transcript.strip():
        raise HTTPException(status_code=400, detail="Transcript cannot be empty")

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(
            content=(
                f"Language: {request.language or 'unknown'}\n"
                f"Transcript: {request.transcript}"
            )
        ),
    ]

    try:

        # Step 1: Generate structured commands
        result = structured_llm.invoke(messages)

        # Step 2: Apply deterministic policy
        validated_result = apply_policy(result)

        # Step 3: Return response to Module 3
        return validated_result

    except ValidationError:

        logger.exception("Invalid model response")

        return clarify(
            "I could not reliably interpret the command. " "Please rephrase it."
        )

    except Exception:

        logger.exception("Command generation failed")

        raise HTTPException(status_code=500, detail="Command generation failed")


