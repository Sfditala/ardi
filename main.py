from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field

MAX_PROJECT_TEXT_LENGTH = 5000  # provisional: set from real Mostaql data


class QualifyRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    text: str = Field(min_length=1, max_length=MAX_PROJECT_TEXT_LENGTH)


app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/qualify")
def qualify(payload: QualifyRequest):
    return {"received": True, "text_length": len(payload.text)}
