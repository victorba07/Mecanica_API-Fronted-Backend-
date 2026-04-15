import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8000/api'
});

// CLIENTES
export const getClientes = () => api.get('/clientes');
export const createCliente = (cliente) => api.post('/clientes', cliente);

// VEHÍCULOS
export const getVehiculos = () => api.get('/vehiculos');
export const getVehiculosPorCliente = (clienteId) => api.get(`/vehiculos/cliente/${clienteId}`);
export const createVehiculo = (vehiculo) => api.post('/vehiculos', vehiculo);

// SERVICIOS
export const getServicios = () => api.get('/servicios');
export const getServicio = (idservicio) => api.get(`/servicios/${idservicio}`);
export const createServicio = (servicio) => api.post('/servicios', servicio);
export const updateServicio = (idservicio, servicio) => api.put(`/servicios/${idservicio}`, servicio);
export const deleteServicio = (idservicio) => api.delete(`/servicios/${idservicio}`);

// ÓRDENES DE SERVICIO
export const getOrdenes = () => api.get('/ordenes');
export const getOrden = (idorden) => api.get(`/ordenes/${idorden}`);
export const createOrden = (orden) => api.post('/ordenes', orden);

export default api;
