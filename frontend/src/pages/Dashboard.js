import React, { useState, useEffect } from 'react';
import { getEmployees, deleteEmployee } from '../services/api';
import { useNavigate } from 'react-router-dom';
import Magnet from '../components/Magnet';

const Dashboard = () => {
  const [employees, setEmployees] = useState([]);
  const [search, setSearch] = useState('');
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    const fetchEmployees = async () => {
      try {
        const response = await getEmployees(search);
        setEmployees(response.data);
        setLoading(false);
      } catch (error) {
        console.error('Error fetching employees:', error);
        setLoading(false);
      }
    };

    // Debounce search
    const timeoutId = setTimeout(() => {
      fetchEmployees();
    }, 300);

    return () => clearTimeout(timeoutId);
  }, [search]);

  const handleLogout = () => {
    localStorage.removeItem('token');
    navigate('/');
  };

  const handleDelete = async (id) => {
    if (window.confirm('Are you sure you want to delete this employee?')) {
      try {
        await deleteEmployee(id);
        // Refresh the employee list
        const response = await getEmployees(search);
        setEmployees(response.data);
      } catch (error) {
        console.error('Error deleting employee:', error);
        alert('Error deleting employee. Please try again.');
      }
    }
  };

  if (loading) {
    return <div className="alert alert-info">Loading employees...</div>;
  }

  return (
    <div className="container mt-4">
      <div className="d-flex justify-content-between align-items-center mb-4">
        <h2>Employee Dashboard</h2>
        <Magnet>
          <button onClick={handleLogout} className="btn btn-outline-danger">Logout</button>
        </Magnet>
      </div>
      
      <div className="row mb-4">
        <div className="col-md-6">
          <input
            type="text"
            placeholder="Search employees by name or role..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="form-control"
          />
        </div>
      </div>
      
      <div className="table-responsive">
        {employees.length > 0 ? (
          <table className="table table-striped table-hover">
            <thead className="table-dark">
              <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Email</th>
                <th>Role</th>
                <th>Date Joined</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {employees.map((employee) => (
                <tr key={employee.id}>
                  <td>{employee.id}</td>
                  <td>{employee.name}</td>
                  <td>{employee.email}</td>
                  <td>{employee.role}</td>
                  <td>{new Date(employee.date_joined).toLocaleDateString()}</td>
                  <td>
                    <Magnet>
                      <button 
                        className="btn btn-sm btn-outline-primary me-2" 
                        onClick={() => navigate(`/edit-employee/${employee.id}`)}
                      >
                        Edit
                      </button>
                    </Magnet>
                    <Magnet>
                      <button 
                        className="btn btn-sm btn-outline-danger" 
                        onClick={() => handleDelete(employee.id)}
                      >
                        Delete
                      </button>
                    </Magnet>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        ) : (
          <div className="alert alert-info">No employees found</div>
        )}
      </div>
      
      <div className="mt-3">
        <Magnet>
          <button onClick={() => navigate('/add-employee')} className="btn btn-primary">
            Add New Employee
          </button>
        </Magnet>
      </div>
    </div>
  );
};

export default Dashboard;