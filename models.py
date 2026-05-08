from sqlmodel import SQLModel, Field
from typing import Optional

class BaseModel(SQLModel):
    id: Optional[int] = Field(default=None, primary_key=True)

class Pokemon(BaseModel, table=True):
    name: str = Field(index=True)
    type1: str
    type2: Optional[str] = None
    height: float
    weight: float
    image_url: Optional[str] = None