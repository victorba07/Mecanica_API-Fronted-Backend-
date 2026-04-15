from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from Backend.database import get_db
import Backend.repositories.cliente_repository as repository
import Backend.schemas.schemas as schemas

router = APIRouter()

@router.get("/clientes")
def leer_clientes(db: Session = Depends(get_db)):
    return repository.get_clientes(db)

@router.post("/clientes")
def crear_nuevo_cliente(cliente: schemas.Clientecreate, db: Session = Depends(get_db)):
    return repository.create_cliente(db, cliente)