from sqlalchemy import Column, Integer, String, Float, ForeignKey, Text
from Backend.database import Base

class Cliente(Base):
    __tablename__ = "cliente"
    idcliente = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    telefono = Column(String(20))
    email = Column(String(100))

class Vehiculo(Base):
    __tablename__ = "vehiculo"
    idvehi = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, ForeignKey("cliente.idcliente"))
    marca = Column(String(50))
    modelo = Column(String(100))

class Servicio(Base):
    __tablename__ = "servicios"
    idservicio = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    descripcion = Column(Text)
    precio = Column(Float)

class OrdenServicio(Base):
    __tablename__ = "orden_servicio"
    id_orden = Column(Integer, primary_key=True, index=True)
    vehiculo_id = Column(Integer, ForeignKey("vehiculo.idvehi"))
    descripcion = Column(Text)
    costo = Column(Float)