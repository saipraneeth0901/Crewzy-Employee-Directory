import React, { useState, useEffect } from 'react';
import { updateEmployee, getEmployees } from '../services/api';
import { useNavigate, useParams } from 'react-router-dom';
import Magnet from '../components/Magnet';

const EditEmployee = () => {
  const { id } = useParams();
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [role, setRole] = useState('');
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const navigate = useNavigate();

  useEffect(() => {
    const fetchEmployee = async () => {
      try {
        const response = await getEmployees();
        const employee = response.data.find(emp => emp.id === parseInt(id));
        if (employee) {
          setName(employee.name);
          setEmail(employee.email);
          setRole(employee.role);
        }
      } catch (err) {
        setError('Error fetching employee details');
        console.error('Error fetching employee:', err);
      }
    };

    fetchEmployee();
  }, [id]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    try {
      const employeeData = { name, email, role };
      await updateEmployee(id, employeeData);
      setSuccess('Employee updated successfully!');
      setError('');
      
      // Redirect back to dashboard after a delay
      setTimeout(() => {
        navigate('/dashboard');
      }, 1500);
    } catch (err) {
      setError('Error updating employee. Please try again.');
      setSuccess('');
      console.error('Error updating employee:', err);
    }
  };

  return (
    <div className="container mt-4">
      <div className="row justify-content-center">
        <div className="col-md-6">
          <div className="card">
            <div className="card-header">
              <h3 className="card-title mb-0">Edit Employee</h3>
            </div>
            <div className="card-body">
              
              {error && <div className="alert alert-danger">{error}</div>}
              {success && <div className="alert alert-success">{success}</div>}
              
              <form onSubmit={handleSubmit}>
                <div className="mb-3">
                  <label htmlFor="name" className="form-label">Name:</label>
                  <input
                    type="text"
                    className="form-control"
                    id="name"
                    value={name}
                    onChange={(e) => setName(e.target.value)}
                    required
                  />
                </div>
                
                <div className="mb-3">
                  <label htmlFor="email" className="form-label">Email:</label>
                  <input
                    type="email"
                    className="form-control"
                    id="email"
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    required
                  />
                </div>
                
                <div className="mb-3">
                  <label htmlFor="role" className="form-label">Role:</label>
                  <input
                    type="text"
                    className="form-control"
                    id="role"
                    value={role}
                    onChange={(e) => setRole(e.target.value)}
                  />
                </div>
                
                <div className="d-grid gap-2 d-md-flex justify-content-md-end">
                  <Magnet>
                    <button type="submit" className="btn btn-primary me-md-2">Update Employee</button>
                  </Magnet>
                  <Magnet>
                    <button 
                      type="button" 
                      onClick={() => navigate('/dashboard')} 
                      className="btn btn-outline-secondary"
                    >
                      Cancel
                    </button>
                  </Magnet>
                </div>
              </form>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default EditEmployee;