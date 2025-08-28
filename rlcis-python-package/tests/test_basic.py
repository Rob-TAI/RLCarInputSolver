#!/usr/bin/env python3
"""
Basic tests for rlcis_py package
"""

import pytest
import rlcis_py
from rlcis_py import Vec, RotMat, SolverCarState, SolverConfig, CarControls

def test_module_import():
    """Test that the module imports correctly."""
    assert rlcis_py is not None
    assert hasattr(rlcis_py, 'Vec')
    assert hasattr(rlcis_py, 'solve')

def test_vec_creation():
    """Test Vec class creation and basic operations."""
    # Default constructor
    v1 = Vec()
    assert v1.x == 0.0
    assert v1.y == 0.0
    assert v1.z == 0.0
    
    # Parameterized constructor
    v2 = Vec(1.0, 2.0, 3.0)
    assert v2.x == 1.0
    assert v2.y == 2.0
    assert v2.z == 3.0
    
    # Copy constructor
    v3 = Vec(v2)
    assert v3.x == 1.0
    assert v3.y == 2.0
    assert v3.z == 3.0

def test_rotmat_creation():
    """Test RotMat class creation."""
    # Identity matrix
    identity = RotMat(
        Vec(1, 0, 0),  # forward
        Vec(0, 1, 0),  # right  
        Vec(0, 0, 1)   # up
    )
    
    assert identity.forward.x == 1.0
    assert identity.right.y == 1.0
    assert identity.up.z == 1.0

def test_solver_car_state():
    """Test SolverCarState creation."""
    pos = Vec(0, 0, 17)
    rot = RotMat(Vec(1, 0, 0), Vec(0, 1, 0), Vec(0, 0, 1))
    vel = Vec(300, 0, 0)
    ang_vel = Vec(0, 0, 0)
    
    state = SolverCarState(pos, rot, vel, ang_vel)
    
    assert state.pos.x == 0.0
    assert state.pos.z == 17.0
    assert state.vel.x == 300.0

def test_solver_config():
    """Test SolverConfig creation and modification."""
    config = SolverConfig()
    
    # Test default values exist
    assert hasattr(config, 'input_deadzone')
    
    # Test modification
    config.input_deadzone = 0.15
    assert config.input_deadzone == 0.15

def test_car_controls():
    """Test CarControls creation."""
    controls = CarControls()
    
    # Check that all expected attributes exist
    assert hasattr(controls, 'throttle')
    assert hasattr(controls, 'steer')  
    assert hasattr(controls, 'boost')
    assert hasattr(controls, 'jump')

def test_solve_without_meshes():
    """Test that solve fails gracefully without collision meshes."""
    # Create minimal valid states
    pos = Vec(0, 0, 17)
    rot = RotMat(Vec(1, 0, 0), Vec(0, 1, 0), Vec(0, 0, 1))
    
    state1 = SolverCarState(pos, rot, Vec(300, 0, 0), Vec(0, 0, 0))
    state2 = SolverCarState(pos, rot, Vec(350, 0, 0), Vec(0, 0, 0))
    
    config = SolverConfig()
    config.input_deadzone = 0.1
    
    # Should raise RuntimeError about missing collision meshes
    with pytest.raises(RuntimeError, match="collision meshes"):
        rlcis_py.solve(state1, state2, 1/30, config)

def test_extension_available():
    """Test extension availability check."""
    # This should work if the package is installed correctly
    assert rlcis_py.is_available() == True
    
    # Error message should be empty when available
    assert rlcis_py.get_import_error() == ""

if __name__ == "__main__":
    # Run tests directly
    pytest.main([__file__, "-v"])