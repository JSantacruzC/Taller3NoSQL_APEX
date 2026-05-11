from datetime import datetime
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pymongo import MongoClient

app = FastAPI()

# Configuración de CORS para permitir peticiones desde cualquier cliente
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# ==========================================
# Configuración de Base de Datos
# ==========================================

MONGO_URI = os.environ.get("MONGO_URI", "mongodb://ISIS2304J09202610:UMVgEG8MHhLc@157.253.236.88:8087")
DB_NAME = os.environ.get("DB_NAME", "ISIS2304J09202610")

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

# ==========================================
# Endpoints
# ==========================================

@app.get("/")
def inicio():
    """Endpoint de verificación de estado."""
    return {"estado": "API funcionando correctamente"}

@app.get('/bares/{bar_id}/comentarios')
def get_comentarios(bar_id: int):
    """Retorna la lista de comentarios asociados a un bar."""
    comentarios = list(db["comentarios_bares"].find(
    {"bar_id": bar_id},
    {"_id": 0}))
    return comentarios

@app.post('/bares/{bar_id}/comentarios')
def post_comentario(bar_id: int, datos: dict):
    """Crea un nuevo comentario para un bar específico."""
    datos['bar_id'] = bar_id
    datos['fecha'] = datetime.now().isoformat()
    db["comentarios_bares"].insert_one(datos)
    datos.pop("_id", None)
    return {'mensaje': 'Comentario guardado'}

# Retornar todos los eventos de un bar desde la colección 'eventos'
@app.get('/bares/{bar_id}/eventos')
def get_eventos(bar_id: int):
    """Retorna todos los eventos de un bar desde la colección 'eventos'."""
    eventos = list(db["eventos"].find(
        {"bar_id": bar_id},
        {"_id": 0}
    ))
    return eventos
 
# Insertar un evento en la colección 'eventos'
# Nota: Agregar 'bar_id' y 'fecha_creacion' al documento antes de guardarlo
@app.post('/bares/{bar_id}/eventos')
def post_evento(bar_id: int, datos: dict):
    """Inserta un evento en la colección 'eventos'."""
    datos['bar_id'] = bar_id
    datos['fecha_creacion'] = datetime.now().isoformat()
    db["eventos"].insert_one(datos)
    datos.pop("_id", None)
    return {'mensaje': 'Evento guardado'}
