from sqlalchemy.orm import Session
from Backend.schemas.schemas import VehiculoCreate, VehiculoResponse
from Backend.repositories.vehiculo_repository import get_vehiculos, get_vehiculos_por_cliente, create_vehiculo


def list_vehiculos(db: Session) -> list[dict]:
    return get_vehiculos(db)


def get_vehiculo_por_cliente(db: Session, cliente_id: int) -> list[dict]:
    return get_vehiculos_por_cliente(db, cliente_id)


def add_vehiculo(db: Session, vehiculo_data: VehiculoCreate) -> VehiculoResponse:
    new_id = create_vehiculo(db, vehiculo_data)
    return VehiculoResponse(idvehi=new_id, **vehiculo_data.dict())
