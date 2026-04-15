from sqlalchemy.orm import Session
from Backend.schemas.schemas import OrdenServicioCreate, OrdenServicioResponse
from Backend.repositories.orden_servicio_repository import (
    get_ordenes,
    get_orden_by_id,
    create_orden,
)

def list_ordenes(db: Session) -> list[dict]:
    return get_ordenes(db)

def get_orden(db: Session, idorden: int) -> dict:
    return get_orden_by_id(db, idorden)

def add_orden(db: Session, orden_data: OrdenServicioCreate) -> dict:
    new_id = create_orden(db, orden_data)
    return {"id_orden": new_id, **orden_data.dict()}
