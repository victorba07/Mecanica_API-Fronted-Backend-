from sqlalchemy.orm import Session
import Backend.models.models as models
from Backend.schemas.schemas import ServicioCreate


def get_servicios(db: Session):
    return db.query(models.Servicio).all()


def get_servicio_by_id(db: Session, idservicio: int):
    return db.query(models.Servicio).filter(models.Servicio.idservicio == idservicio).first()


def create_servicio(db: Session, servicio: ServicioCreate) -> int:
    db_servicio = models.Servicio(
        nombre=servicio.nombre,
        descripcion=servicio.descripcion,
        precio=servicio.precio
    )
    db.add(db_servicio)
    db.commit()
    db.refresh(db_servicio)
    return db_servicio.idservicio


def update_servicio(db: Session, idservicio: int, servicio: ServicioCreate) -> bool:
    db_servicio = db.query(models.Servicio).filter(models.Servicio.idservicio == idservicio).first()
    if db_servicio:
        db_servicio.nombre = servicio.nombre
        db_servicio.descripcion = servicio.descripcion
        db_servicio.precio = servicio.precio
        db.commit()
        return True
    return False


def delete_servicio(db: Session, idservicio: int) -> bool:
    db_servicio = db.query(models.Servicio).filter(models.Servicio.idservicio == idservicio).first()
    if db_servicio:
        db.delete(db_servicio)
        db.commit()
        return True
    return False
