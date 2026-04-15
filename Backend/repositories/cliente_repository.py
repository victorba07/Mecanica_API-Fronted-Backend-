from sqlalchemy.orm import Session
import Backend.models as models, Backend.schemas.schemas as schemas

def get_clientes(db: Session):
    return db.query(models.Cliente).all()

def create_cliente(db: Session, cliente: schemas.Clientecreate):
    db_cliente = models.Cliente(
        nombre=cliente.nombre, 
        telefono=cliente.telefono, 
        email=cliente.email
    )
    db.add(db_cliente)
    db.commit()
    db.refresh(db_cliente)
    return db_cliente