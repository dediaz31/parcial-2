import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
SUPABASE_BUCKET = os.getenv("SUPABASE_BUCKET")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def upload_image_to_supabase(file, filename: str) -> str:
    # Subir el archivo al bucket
    response = supabase.storage.from_(SUPABASE_BUCKET).upload(filename, file)
    if response.status_code != 200:
        raise Exception("Error uploading image")
    # Obtener la URL pública
    url = supabase.storage.from_(SUPABASE_BUCKET).get_public_url(filename)
    return url