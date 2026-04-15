from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from Backend.database import get_db
from Backend.schemas.schemas import OrdenServicioCreate, OrdenServicioResponse
from Backend.services.orden_servicio_service import (
    list_ordenes,
    get_orden,
    add_orden,
)

router = APIRouter()

@router.get("/ordenes")
def ver_ordenes(db: Session = Depends(get_db)):
    return list_ordenes(db)

@router.get("/ordenes/{idorden}")
def ver_orden(idorden: int, db: Session = Depends(get_db)):
    return get_orden(db, idorden)

@router.post("/ordenes")
def crear_orden(orden: OrdenServicioCreate, db: Session = Depends(get_db)):
    return add_orden(db, orden)
