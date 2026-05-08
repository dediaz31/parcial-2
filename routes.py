from fastapi import APIRouter, HTTPException, UploadFile, File
from sqlmodel import select
from typing import List
from database import SessionDep
from models import Pokemon
from schemas import PokemonCreate, PokemonUpdate, Pokemon as PokemonSchema
from utils_supabase import upload_image_to_supabase
import uuid

router = APIRouter()

@router.get("/pokemons", response_model=List[PokemonSchema])
def get_all_pokemons(session: SessionDep):
    pokemons = session.exec(select(Pokemon)).all()
    return pokemons

@router.get("/pokemons/{pokemon_id}", response_model=PokemonSchema)
def get_pokemon_by_id(pokemon_id: int, session: SessionDep):
    pokemon = session.get(Pokemon, pokemon_id)
    if not pokemon:
        raise HTTPException(status_code=404, detail="Pokemon not found")
    return pokemon

@router.get("/pokemons/search/{name}", response_model=List[PokemonSchema])
def search_pokemon_by_name(name: str, session: SessionDep):
    pokemons = session.exec(select(Pokemon).where(Pokemon.name.ilike(f"%{name}%"))).all()
    return pokemons

@router.post("/pokemons", response_model=PokemonSchema, status_code=201)
def create_pokemon(pokemon: PokemonCreate, session: SessionDep):
    db_pokemon = Pokemon(**pokemon.dict())
    session.add(db_pokemon)
    session.commit()
    session.refresh(db_pokemon)
    return db_pokemon

@router.put("/pokemons/{pokemon_id}", response_model=PokemonSchema)
def update_pokemon(pokemon_id: int, pokemon_update: PokemonUpdate, session: SessionDep):
    pokemon = session.get(Pokemon, pokemon_id)
    if not pokemon:
        raise HTTPException(status_code=404, detail="Pokemon not found")
    for key, value in pokemon_update.dict(exclude_unset=True).items():
        setattr(pokemon, key, value)
    session.commit()
    session.refresh(pokemon)
    return pokemon

@router.delete("/pokemons/{pokemon_id}", status_code=204)
def delete_pokemon(pokemon_id: int, session: SessionDep):
    pokemon = session.get(Pokemon, pokemon_id)
    if not pokemon:
        raise HTTPException(status_code=404, detail="Pokemon not found")
    session.delete(pokemon)
    session.commit()
    return

@router.post("/pokemons/{pokemon_id}/upload-image", response_model=PokemonSchema)
def upload_pokemon_image(pokemon_id: int, file: UploadFile = File(...), session: SessionDep):
    pokemon = session.get(Pokemon, pokemon_id)
    if not pokemon:
        raise HTTPException(status_code=404, detail="Pokemon not found")
    # Generar nombre único
    filename = f"{uuid.uuid4()}_{file.filename}"
    # Subir a Supabase
    image_url = upload_image_to_supabase(file.file, filename)
    # Actualizar en BD
    pokemon.image_url = image_url
    session.commit()
    session.refresh(pokemon)
    return pokemon