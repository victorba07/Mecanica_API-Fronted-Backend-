#!/usr/bin/env python
"""Script de prueba para verificar la conexión a la base de datos"""

from Backend.database import SessionLocal, engine, Base
from Backend.models.models import Cliente, Vehiculo, Servicio, OrdenServicio

print("=" * 60)
print("VERIFICANDO CONEXIÓN A LA BASE DE DATOS")
print("=" * 60)

try:
    # Crear las tablas
    print("\n1. Creando tablas en la base de datos...")
    Base.metadata.create_all(bind=engine)
    print("   ✓ Tablas creadas o verificadas")
    
    # Probar conexión
    print("\n2. Probando conexión...")
    db = SessionLocal()
    
    # Contar clientes
    count = db.query(Cliente).count()
    print(f"   ✓ Conexión exitosa | Clientes: {count}")
    
    db.close()
    
    print("\n" + "=" * 60)
    print("SISTEMA LISTO PARA USAR")
    print("=" * 60)
    print("\nEjecutar:")
    print("  uvicorn Backend.main:app --reload")
    print("\n")
    
except Exception as e:
    print(f"\n✗ ERROR: {str(e)}")
    print("\nVerifica:")
    print("  - La base de datos está corriendo")
    print("  - Las credenciales son correctas (usuario: admin)")
    print("  - La base de datos 'taller_db' existe")
