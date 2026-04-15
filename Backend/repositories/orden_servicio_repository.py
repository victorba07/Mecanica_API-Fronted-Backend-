from sqlalchemy.orm import Session
import pymysql
import Backend.models.models as models
from Backend.schemas.schemas import OrdenServicioCreate

def get_ordenes(db: Session):
    return db.query(models.OrdenServicio).all()

def get_orden_by_id(db: Session, idorden: int):
    return db.query(models.OrdenServicio).filter(models.OrdenServicio.id_orden == idorden).first()

def create_orden(db: Session, orden_data: OrdenServicioCreate) -> int:
    db_orden = models.OrdenServicio(
        vehiculo_id=orden_data.vehiculo_id,
        descripcion=orden_data.descripcion,
        costo=orden_data.costo
    )
    db.add(db_orden)
    db.commit()
    db.refresh(db_orden)
    return db_orden.id_orden
