from pydantic import BaseModel, Field, field_validator

class AIFeedback(BaseModel):
    explanation: str
    hints: list[str] = Field(min_length=3, max_length=3)
    transfer_objective: str
    confidence: float = Field(ge=0.0, le=1.0)

    @field_validator("hints")
    @classmethod
    def hints_must_be_nonempty(cls, value):
        if any(not hint.strip() for hint in value):
            raise ValueError("Hints must not be empty.")
        return value
