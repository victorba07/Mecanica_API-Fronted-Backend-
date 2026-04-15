from pydantic import BaseModel

class clienteBase(BaseModel):
    nombre: str
    telefono: str
    email: str

class Clientecreate(clienteBase):
    pass

class ClienteResponse(clienteBase):
    idcliente: int

class VehiculoBase(BaseModel):
    marca: str
    modelo: str

class VehiculoCreate(VehiculoBase):
    cliente_id: int

class VehiculoResponse(VehiculoBase):
    idvehi: int
    cliente_id: int

class ClienteVehiculoCreate(BaseModel):
  
    cliente: Clientecreate
    vehiculo: VehiculoBase

class ServicioBase(BaseModel):
    nombre: str
    descripcion: str
    precio: float

class ServicioCreate(ServicioBase):
    pass

class ServicioResponse(ServicioBase):
    idservicio: int

class OrdenServicioBase(BaseModel):
    vehiculo_id: int
    descripcion: str
    costo: float

class OrdenServicioCreate(OrdenServicioBase):
    pass

class OrdenServicioResponse(OrdenServicioBase):
    id_orden: int