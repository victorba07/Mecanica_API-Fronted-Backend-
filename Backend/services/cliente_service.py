from Backend.schemas.schemas  import ClienteCreate, Cliente
from Backend.repositories.cliente_repository import get_clientes, create_cliente


def list_clientes() -> list[dict]:
    return get_clientes()


def add_cliente(cliente_data: ClienteCreate) -> Cliente:
    new_id = create_cliente(cliente_data)
    return Cliente(idcliente=new_id, **cliente_data.dict())
