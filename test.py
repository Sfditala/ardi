from pydantic import BaseModel, Field, ConfigDict, ValidationError


class QualifyRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    text: str = Field(
        ..., min_length=1, max_length=1000, description="The text to be qualified."
    )


try:
    response = QualifyRequest(text=12345)
    print(response)
except ValidationError as e:
    print(e.json())
