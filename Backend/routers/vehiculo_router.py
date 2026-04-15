from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from Backend.database import get_db
from Backend.schemas.schemas import VehiculoCreate, VehiculoResponse
from Backend.services.vehiculo_service import (
    list_vehiculos,
    get_vehiculo_por_cliente,
    add_vehiculo,
)

router = APIRouter()

@router.get("/vehiculos")
def ver_vehiculos(db: Session = Depends(get_db)):
    return list_vehiculos(db)

@router.get("/vehiculos/cliente/{cliente_id}")
def ver_vehiculos_cliente(cliente_id: int, db: Session = Depends(get_db)):
    return get_vehiculo_por_cliente(db, cliente_id)

@router.post("/vehiculos")
def crear_vehiculo(vehiculo: VehiculoCreate, db: Session = Depends(get_db)):
    return add_vehiculo(db, vehiculo)
