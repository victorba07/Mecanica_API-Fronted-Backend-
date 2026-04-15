from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from Backend.database import get_db
from Backend.schemas.schemas import ServicioCreate, ServicioResponse
from Backend.services.servicios_service import (
    list_servicios,
    get_servicio,
    add_servicio,
    modify_servicio,
    remove_servicio,
)

router = APIRouter()


@router.get("/servicios")
def ver_servicios(db: Session = Depends(get_db)):
    return list_servicios(db)


@router.get("/servicios/{idservicio}")
def ver_servicio(idservicio: int, db: Session = Depends(get_db)):
    return get_servicio(db, idservicio)


@router.post("/servicios")
def crear_servicio(servicio: ServicioCreate, db: Session = Depends(get_db)):
    return add_servicio(db, servicio)


@router.put("/servicios/{idservicio}")
def actualizar_servicio(idservicio: int, servicio: ServicioCreate, db: Session = Depends(get_db)):
    return modify_servicio(db, idservicio, servicio)


@router.delete("/servicios/{idservicio}")
def eliminar_servicio(idservicio: int, db: Session = Depends(get_db)):
    remove_servicio(db, idservicio)
    return {"message": f"Servicio {idservicio} eliminado"}
