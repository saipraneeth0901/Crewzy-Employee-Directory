import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link, useLocation } from 'react-router-dom';
import Login from './pages/Login';
import Dashboard from './pages/Dashboard';
import AddEmployee from './pages/AddEmployee';
import EditEmployee from './pages/EditEmployee';
import Register from './pages/Register';
import PrivateRoute from './components/PrivateRoute';
import Magnet from './components/Magnet';
import Particles from './components/Particles';
import './App.css';

function App() {
  return (
    <Router>
      <div className="App">
        <Header />
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />

          <Route 
            path="/dashboard" 
            element={
              <PrivateRoute>
                <Dashboard />
              </PrivateRoute>
            } 
          />
          <Route 
            path="/add-employee" 
            element={
              <PrivateRoute>
                <AddEmployee />
              </PrivateRoute>
            } 
          />
          <Route 
            path="/edit-employee/:id" 
            element={
              <PrivateRoute>
                <EditEmployee />
              </PrivateRoute>
            } 
          />
        </Routes>
      </div>
    </Router>
  );
}

const Header = () => {
  const location = useLocation();
  const token = localStorage.getItem('token');
  
  return (
    <nav className="navbar navbar-expand-lg navbar-dark bg-dark px-4">
      <span className="navbar-brand fw-bold">
        Crewzy Employee Directory
      </span>

      <div className="ms-auto d-flex gap-3">
        <Magnet>
          <Link className={`btn btn-outline-light ${location.pathname === '/' || location.pathname === '/home' ? 'active' : ''}`} to="/">Home</Link>
        </Magnet>
        {!token ? (
          <>
            <Magnet>
              <Link className={`btn btn-outline-light ${location.pathname === '/login' ? 'active' : ''}`} to="/login">Login</Link>
            </Magnet>
            <Magnet>
              <Link className={`btn btn-outline-light ${location.pathname === '/register' ? 'active' : ''}`} to="/register">Register</Link>
            </Magnet>
          </>
        ) : (
          <>
            <Magnet>
              <Link className={`btn btn-outline-light ${location.pathname === '/dashboard' ? 'active' : ''}`} to="/dashboard">Dashboard</Link>
            </Magnet>
            <Magnet>
              <button 
                className="btn btn-outline-light"
                onClick={() => {localStorage.removeItem('token'); window.location.href='/';}}
              >
                Logout
              </button>
            </Magnet>
          </>
        )}
      </div>
    </nav>
  );
};

const Home = () => {
  return (
    <div className="home" style={{ position: 'relative', overflow: 'hidden' }}>
      <Particles
        particleColors={['#ffffff', '#e2e8f0', '#cbd5e1']}
        particleCount={150}
        particleSpread={10}
        speed={0.1}
        particleBaseSize={2}
        moveParticlesOnHover={true}
        alphaParticles={false}
        disableRotation={false}
      />
      <div className="container text-center mt-5" style={{ position: 'relative', zIndex: 1 }}>
        <div className="card p-5">
          <h1 className="fw-bold mb-3">
            Manage Your Workforce Effortlessly
          </h1>
          <p className="text-muted mb-4 fs-5">
            Secure employee management with role-based access and real-time search.
          </p>

          <div className="d-flex justify-content-center gap-3">
            <Magnet>
              <Link to="/login" className="btn btn-primary btn-lg">Login</Link>
            </Magnet>
            <Magnet>
              <Link to="/register" className="btn btn-outline-primary btn-lg">Register</Link>
            </Magnet>
          </div>
        </div>
      </div>
    </div>
  );
};


export default App;