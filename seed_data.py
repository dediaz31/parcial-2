from sqlmodel import Session
from database import engine, create_all_tables
from models import Pokemon

# Datos de ejemplo de Pokémon
pokemons_data = [
    {
        "name": "Pikachu",
        "type1": "Electric",
        "type2": None,
        "height": 0.4,
        "weight": 6.0,
        "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png"
    },
    {
        "name": "Charizard",
        "type1": "Fire",
        "type2": "Flying",
        "height": 1.7,
        "weight": 90.5,
        "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/6.png"
    },
    {
        "name": "Blastoise",
        "type1": "Water",
        "type2": None,
        "height": 1.6,
        "weight": 85.5,
        "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/9.png"
    },
    {
        "name": "Venusaur",
        "type1": "Grass",
        "type2": "Poison",
        "height": 2.0,
        "weight": 100.0,
        "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/3.png"
    },
    {
        "name": "Dragonite",
        "type1": "Dragon",
        "type2": "Flying",
        "height": 2.2,
        "weight": 210.0,
        "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/149.png"
    },
    {
        "name": "Gengar",
        "type1": "Ghost",
        "type2": "Poison",
        "height": 1.5,
        "weight": 40.5,
        "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/94.png"
    },
    {
        "name": "Alakazam",
        "type1": "Psychic",
        "type2": None,
        "height": 1.5,
        "weight": 48.0,
        "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/65.png"
    },
    {
        "name": "Machamp",
        "type1": "Fighting",
        "type2": None,
        "height": 1.6,
        "weight": 130.0,
        "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/68.png"
    },
    {
        "name": "Golem",
        "type1": "Rock",
        "type2": "Ground",
        "height": 1.4,
        "weight": 300.0,
        "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/76.png"
    },
    {
        "name": "Arcanine",
        "type1": "Fire",
        "type2": None,
        "height": 1.9,
        "weight": 155.0,
        "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/59.png"
    }
]

def seed_database():
    """Insertar datos de ejemplo en la BD"""
    create_all_tables()
    
    with Session(engine) as session:
        for pokemon_data in pokemons_data:
            pokemon = Pokemon(**pokemon_data)
            session.add(pokemon)
        session.commit()
        print(f"✅ {len(pokemons_data)} Pokémon insertados exitosamente!")

if __name__ == "__main__":
    seed_database()
