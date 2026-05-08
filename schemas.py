from pydantic import BaseModel
from typing import Optional

class PokemonBase(BaseModel):
    name: str
    type1: str
    type2: Optional[str] = None
    height: float
    weight: float
    image_url: Optional[str] = None

class PokemonCreate(PokemonBase):
    pass

class PokemonUpdate(BaseModel):
    name: Optional[str] = None
    type1: Optional[str] = None
    type2: Optional[str] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    image_url: Optional[str] = None

class Pokemon(PokemonBase):
    id: int