import { useEffect, useState } from 'react';
import {
  getClientes, createCliente,
  getVehiculos, createVehiculo,
  getServicios,
  getOrdenes, createOrden
} from './services/api';
import './App.css';

function App() {
  const [activeTab, setActiveTab] = useState('clientes');
  const [message, setMessage] = useState({ type: '', text: '' });

  // CLIENTES
  const [clientes, setClientes] = useState([]);
  const [nuevoCliente, setNuevoCliente] = useState({ nombre: '', telefono: '', email: '' });

  // VEHÍCULOS
  const [vehiculos, setVehiculos] = useState([]);
  const [nuevoVehiculo, setNuevoVehiculo] = useState({ cliente_id: '', marca: '', modelo: '' });

  // SERVICIOS
  const [servicios, setServicios] = useState([]);

  // ÓRDENES
  const [ordenes, setOrdenes] = useState([]);
  const [nuevaOrden, setNuevaOrden] = useState({ vehiculo_id: '', descripcion: '', costo: '' });

  // Cargar datos al montar el componente
  useEffect(() => {
    cargarClientes();
    cargarVehiculos();
    cargarServicios();
    cargarOrdenes();
  }, []);

  // FUNCIONES CLIENTES
  const cargarClientes = async () => {
    try {
      const res = await getClientes();
      setClientes(res.data);
    } catch (error) {
      mostrarMensaje('error', 'Error al cargar clientes');
    }
  };

  const handleAgregarCliente = async (e) => {
    e.preventDefault();
    if (!nuevoCliente.nombre || !nuevoCliente.telefono || !nuevoCliente.email) {
      mostrarMensaje('error', 'Completa todos los campos');
      return;
    }
    try {
      await createCliente(nuevoCliente);
      setNuevoCliente({ nombre: '', telefono: '', email: '' });
      cargarClientes();
      mostrarMensaje('success', 'Cliente agregado exitosamente');
    } catch (error) {
      mostrarMensaje('error', 'Error al agregar cliente');
    }
  };

  // FUNCIONES VEHÍCULOS
  const cargarVehiculos = async () => {
    try {
      const res = await getVehiculos();
      setVehiculos(res.data);
    } catch (error) {
      mostrarMensaje('error', 'Error al cargar vehículos');
    }
  };

  const handleAgregarVehiculo = async (e) => {
    e.preventDefault();
    if (!nuevoVehiculo.cliente_id || !nuevoVehiculo.marca || !nuevoVehiculo.modelo) {
      mostrarMensaje('error', 'Completa todos los campos');
      return;
    }
    try {
      await createVehiculo({
        cliente_id: parseInt(nuevoVehiculo.cliente_id),
        marca: nuevoVehiculo.marca,
        modelo: nuevoVehiculo.modelo
      });
      setNuevoVehiculo({ cliente_id: '', marca: '', modelo: '' });
      cargarVehiculos();
      mostrarMensaje('success', 'Vehículo agregado exitosamente');
    } catch (error) {
      mostrarMensaje('error', 'Error al agregar vehículo');
    }
  };

  // FUNCIONES SERVICIOS
  const cargarServicios = async () => {
    try {
      const res = await getServicios();
      setServicios(res.data);
    } catch (error) {
      mostrarMensaje('error', 'Error al cargar servicios');
    }
  };

  // FUNCIONES ÓRDENES
  const cargarOrdenes = async () => {
    try {
      const res = await getOrdenes();
      setOrdenes(res.data);
    } catch (error) {
      mostrarMensaje('error', 'Error al cargar órdenes');
    }
  };

  const handleAgregarOrden = async (e) => {
    e.preventDefault();
    if (!nuevaOrden.vehiculo_id || !nuevaOrden.descripcion || !nuevaOrden.costo) {
      mostrarMensaje('error', 'Completa todos los campos');
      return;
    }
    try {
      await createOrden({
        vehiculo_id: parseInt(nuevaOrden.vehiculo_id),
        descripcion: nuevaOrden.descripcion,
        costo: parseFloat(nuevaOrden.costo)
      });
      setNuevaOrden({ vehiculo_id: '', descripcion: '', costo: '' });
      cargarOrdenes();
      mostrarMensaje('success', 'Orden créada exitosamente');
    } catch (error) {
      mostrarMensaje('error', 'Error al crear orden');
    }
  };

  const mostrarMensaje = (tipo, texto) => {
    setMessage({ type: tipo, text: texto });
    setTimeout(() => setMessage({ type: '', text: '' }), 3000);
  };

  const getNombreCliente = (clienteId) => {
    const cliente = clientes.find(c => c.idcliente === clienteId);
    return cliente ? cliente.nombre : 'Desconocido';
  };

  const getVehiculo = (vehiculoId) => {
    const vehiculo = vehiculos.find(v => v.idvehi === vehiculoId);
    return vehiculo ? `${vehiculo.marca} ${vehiculo.modelo}` : 'Desconocido';
  };

  return (
    <div className="app">
      <div className="container">
        <header>
          <h1>Gestión de Taller Mecánico</h1>
          <p>Sistema de gestión para clientes, vehículos, servicios y órdenes de servicio</p>
        </header>

        {message.text && (
          <div className={`${message.type}-message`}>
            {message.text}
          </div>
        )}

        <div className="tabs">
          <button
            className={`tab-button ${activeTab === 'clientes' ? 'active' : ''}`}
            onClick={() => setActiveTab('clientes')}
          >
            Clientes
          </button>
          <button
            className={`tab-button ${activeTab === 'vehiculos' ? 'active' : ''}`}
            onClick={() => setActiveTab('vehiculos')}
          >
            Vehículos
          </button>
          <button
            className={`tab-button ${activeTab === 'servicios' ? 'active' : ''}`}
            onClick={() => setActiveTab('servicios')}
          >
            Servicios
          </button>
          <button
            className={`tab-button ${activeTab === 'ordenes' ? 'active' : ''}`}
            onClick={() => setActiveTab('ordenes')}
          >
            Órdenes
          </button>
        </div>

        <div className="tab-content">
          {/* TAB CLIENTES */}
          {activeTab === 'clientes' && (
            <>
              <div className="form-section">
                <h2>Agregar Nuevo Cliente</h2>
                <form onSubmit={handleAgregarCliente}>
                  <div className="form-row">
                    <div className="form-group">
                      <label>Nombre</label>
                      <input
                        type="text"
                        placeholder="Juan Pérez"
                        value={nuevoCliente.nombre}
                        onChange={e => setNuevoCliente({...nuevoCliente, nombre: e.target.value})}
                      />
                    </div>
                    <div className="form-group">
                      <label>Teléfono</label>
                      <input
                        type="tel"
                        placeholder="+34 123 456 789"
                        value={nuevoCliente.telefono}
                        onChange={e => setNuevoCliente({...nuevoCliente, telefono: e.target.value})}
                      />
                    </div>
                  </div>
                  <div className="form-group">
                    <label>Email</label>
                    <input
                      type="email"
                      placeholder="juan@ejemplo.com"
                      value={nuevoCliente.email}
                      onChange={e => setNuevoCliente({...nuevoCliente, email: e.target.value})}
                    />
                  </div>
                  <button type="submit">Agregar Cliente</button>
                </form>
              </div>

              <h2 style={{marginBottom: '20px'}}>Listado de Clientes</h2>
              {clientes.length === 0 ? (
                <div className="empty-state">
                  <p>No hay clientes registrados</p>
                </div>
              ) : (
                <table>
                  <thead>
                    <tr>
                      <th>ID</th>
                      <th>Nombre</th>
                      <th>Teléfono</th>
                      <th>Email</th>
                    </tr>
                  </thead>
                  <tbody>
                    {clientes.map(c => (
                      <tr key={c.idcliente}>
                        <td>{c.idcliente}</td>
                        <td>{c.nombre}</td>
                        <td>{c.telefono}</td>
                        <td>{c.email}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              )}
            </>
          )}

          {/* TAB VEHÍCULOS */}
          {activeTab === 'vehiculos' && (
            <>
              <div className="form-section">
                <h2>Registrar Nuevo Vehículo</h2>
                <form onSubmit={handleAgregarVehiculo}>
                  <div className="form-row">
                    <div className="form-group">
                      <label>Cliente</label>
                      <select
                        value={nuevoVehiculo.cliente_id}
                        onChange={e => setNuevoVehiculo({...nuevoVehiculo, cliente_id: e.target.value})}
                      >
                        <option value="">Seleccionar cliente</option>
                        {clientes.map(c => (
                          <option key={c.idcliente} value={c.idcliente}>{c.nombre}</option>
                        ))}
                      </select>
                    </div>
                    <div className="form-group">
                      <label>Marca</label>
                      <input
                        type="text"
                        placeholder="Toyota"
                        value={nuevoVehiculo.marca}
                        onChange={e => setNuevoVehiculo({...nuevoVehiculo, marca: e.target.value})}
                      />
                    </div>
                  </div>
                  <div className="form-group">
                    <label>Modelo</label>
                    <input
                      type="text"
                      placeholder="Corolla 2020"
                      value={nuevoVehiculo.modelo}
                      onChange={e => setNuevoVehiculo({...nuevoVehiculo, modelo: e.target.value})}
                    />
                  </div>
                  <button type="submit">Registrar Vehículo</button>
                </form>
              </div>

              <h2 style={{marginBottom: '20px'}}>Listado de Vehículos</h2>
              {vehiculos.length === 0 ? (
                <div className="empty-state">
                  <p>No hay vehículos registrados</p>
                </div>
              ) : (
                <table>
                  <thead>
                    <tr>
                      <th>ID</th>
                      <th>Marca</th>
                      <th>Modelo</th>
                      <th>Cliente</th>
                    </tr>
                  </thead>
                  <tbody>
                    {vehiculos.map(v => (
                      <tr key={v.idvehi}>
                        <td>{v.idvehi}</td>
                        <td>{v.marca}</td>
                        <td>{v.modelo}</td>
                        <td>{getNombreCliente(v.cliente_id)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              )}
            </>
          )}

          {/* TAB SERVICIOS */}
          {activeTab === 'servicios' && (
            <>
              <h2 style={{marginBottom: '20px'}}>Servicios Disponibles</h2>
              {servicios.length === 0 ? (
                <div className="empty-state">
                  <p>No hay servicios disponibles</p>
                </div>
              ) : (
                <table>
                  <thead>
                    <tr>
                      <th>ID</th>
                      <th>Nombre</th>
                      <th>Descripción</th>
                      <th>Precio</th>
                    </tr>
                  </thead>
                  <tbody>
                    {servicios.map(s => (
                      <tr key={s.idservicio}>
                        <td>{s.idservicio}</td>
                        <td>{s.nombre}</td>
                        <td>{s.descripcion}</td>
                        <td>${s.precio.toFixed(2)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              )}
            </>
          )}

          {/* TAB ÓRDENES */}
          {activeTab === 'ordenes' && (
            <>
              <div className="form-section">
                <h2>Crear Nueva Orden de Servicio</h2>
                <form onSubmit={handleAgregarOrden}>
                  <div className="form-row">
                    <div className="form-group">
                      <label>Vehículo</label>
                      <select
                        value={nuevaOrden.vehiculo_id}
                        onChange={e => setNuevaOrden({...nuevaOrden, vehiculo_id: e.target.value})}
                      >
                        <option value="">Seleccionar vehículo</option>
                        {vehiculos.map(v => (
                          <option key={v.idvehi} value={v.idvehi}>
                            {v.marca} {v.modelo} - {getNombreCliente(v.cliente_id)}
                          </option>
                        ))}
                      </select>
                    </div>
                    <div className="form-group">
                      <label>Costo</label>
                      <input
                        type="number"
                        placeholder="100.00"
                        step="0.01"
                        value={nuevaOrden.costo}
                        onChange={e => setNuevaOrden({...nuevaOrden, costo: e.target.value})}
                      />
                    </div>
                  </div>
                  <div className="form-group">
                    <label>Descripción</label>
                    <textarea
                      placeholder="Describe el servicio a realizar..."
                      value={nuevaOrden.descripcion}
                      onChange={e => setNuevaOrden({...nuevaOrden, descripcion: e.target.value})}
                      rows="4"
                    />
                  </div>
                  <button type="submit">Crear Orden</button>
                </form>
              </div>

              <h2 style={{marginBottom: '20px'}}>Órdenes de Servicio</h2>
              {ordenes.length === 0 ? (
                <div className="empty-state">
                  <p>No hay órdenes registradas</p>
                </div>
              ) : (
                <table>
                  <thead>
                    <tr>
                      <th>ID</th>
                      <th>Vehículo</th>
                      <th>Descripción</th>
                      <th>Costo</th>
                    </tr>
                  </thead>
                  <tbody>
                    {ordenes.map(o => (
                      <tr key={o.id_orden}>
                        <td>{o.id_orden}</td>
                        <td>{getVehiculo(o.vehiculo_id)}</td>
                        <td>{o.descripcion}</td>
                        <td>${o.costo.toFixed(2)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              )}
            </>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;