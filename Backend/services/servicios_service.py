from sqlalchemy.orm import Session
from Backend.schemas.schemas import ServicioCreate, ServicioResponse
from Backend.repositories.servicios_repository import (
    get_servicios,
    get_servicio_by_id,
    create_servicio,
    update_servicio,
    delete_servicio,
)


def list_servicios(db: Session) -> list[dict]:
    return get_servicios(db)


def get_servicio(db: Session, idservicio: int) -> dict:
    return get_servicio_by_id(db, idservicio)


def add_servicio(db: Session, servicio_data: ServicioCreate) -> ServicioResponse:
    new_id = create_servicio(db, servicio_data)
    return ServicioResponse(idservicio=new_id, **servicio_data.dict())


def modify_servicio(db: Session, idservicio: int, servicio_data: ServicioCreate) -> ServicioResponse:
    update_servicio(db, idservicio, servicio_data)
    return ServicioResponse(idservicio=idservicio, **servicio_data.dict())


def remove_servicio(db: Session, idservicio: int) -> bool:
    return delete_servicio(db, idservicio)
