"""Script para crear las tablas de la base de datos"""

from Backend.database import engine, Base
from Backend.models.models import Cliente, Vehiculo, Servicio, OrdenServicio

# Crear todas las tablas
Base.metadata.create_all(bind=engine)

print("✓ Tablas creadas o verificadas en la base de datos")
