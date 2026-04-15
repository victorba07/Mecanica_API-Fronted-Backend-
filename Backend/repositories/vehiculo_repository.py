from sqlalchemy.orm import Session
import Backend.models.models as models
import Backend.schemas.schemas as schemas


def get_vehiculos(db: Session):
    return db.query(models.Vehiculo).all()


def get_vehiculos_por_cliente(db: Session, cliente_id: int):
    return db.query(models.Vehiculo).filter(models.Vehiculo.cliente_id == cliente_id).all()


def create_vehiculo(db: Session, vehiculo: schemas.VehiculoCreate) -> int:
    db_vehiculo = models.Vehiculo(
        cliente_id=vehiculo.cliente_id,
        marca=vehiculo.marca,
        modelo=vehiculo.modelo
    )
    db.add(db_vehiculo)
    db.commit()
    db.refresh(db_vehiculo)
    return db_vehiculo.idvehi
