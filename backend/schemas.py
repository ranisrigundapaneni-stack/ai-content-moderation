from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

class PostCreate(BaseModel):
    content: str = Field(..., description="Post content")
    model_config = ConfigDict(from_attributes=True)

class PostResponse(BaseModel):
    id: int
    content: str
    label: str
    confidence: float
    timestamp: datetime
    model_config = ConfigDict(from_attributes=True)
