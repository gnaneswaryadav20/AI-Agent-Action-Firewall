from pydantic import BaseModel, Field


class SecurityRequest(BaseModel):

    agent_id: str = Field(min_length=1)

    user_id: str = Field(min_length=1)

    action: str

    resource: str

    sensitivity: str