from fastapi import FastAPI
from Backend.routers.cliente_router import router as cliente_router
from Backend.routers.servicios_router import router as servicios_router
from Backend.routers.orden_servicio_router import router as orden_servicio_router
from Backend.routers.vehiculo_router import router as vehiculo_router
from Backend.database import engine, Base
from fastapi.middleware.cors import CORSMiddleware

# Crear las tablas en la base de datos
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Mecanica API", version="1.0.0")

app.include_router(cliente_router, prefix="/api", tags=["Mecanica"])
app.include_router(vehiculo_router, prefix="/api", tags=["Vehiculos"])
app.include_router(servicios_router, prefix="/api", tags=["Servicios"])
app.include_router(orden_servicio_router, prefix="/api", tags=["Ordenes de Servicio"])

@app.get("/")
def root():
    return {"message": "API de Mecanica - Gestión de Clientes, Vehículos y Órdenes de Servicio"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
    allow_headers=["*"],
)
