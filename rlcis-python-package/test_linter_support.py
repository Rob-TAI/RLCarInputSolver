#!/usr/bin/env python3
"""
Test script to verify linter support and type checking works correctly.

This script should show proper autocomplete, type hints, and error detection
in your IDE when the package is installed.
"""

# This should provide full autocomplete and type hints
import rlcis_py
from rlcis_py import Vec, RotMat, SolverCarState, SolverConfig, CarControls

def test_type_hints():
    """Test that type hints work correctly."""
    
    # IDE should show Vec constructor parameters and autocomplete methods
    pos: Vec = Vec(0.0, 0.0, 17.0)
    
    # Should show x, y, z properties with float type
    x_coord: float = pos.x
    
    # Should show Vec properties like x, y, z
    # Note: Currently only basic properties are available
    # length: float = pos.length()  # Not implemented yet
    
    # Should show RotMat constructor options
    rotation: RotMat = RotMat(
        Vec(1, 0, 0),  # forward
        Vec(0, 1, 0),  # right  
        Vec(0, 0, 1)   # up
    )
    
    # Should show forward, right, up properties
    forward: Vec = rotation.forward
    
    # Should show SolverCarState constructor
    car_state: SolverCarState = SolverCarState(
        pos,                    # position
        rotation,              # rotation
        Vec(300, 0, 0),       # velocity
        Vec(0, 0, 0)          # angular velocity
    )
    
    # Should show all car_state properties with correct types
    velocity: Vec = car_state.vel
    angular_vel: Vec = car_state.ang_vel
    position: Vec = car_state.pos
    rotation_matrix: RotMat = car_state.rot_mat
    
    # Should show SolverConfig properties
    config: SolverConfig = SolverConfig()
    config.input_deadzone = 0.1  # Should be recognized as float
    
    # Should show solve function signature with proper return type
    try:
        result = rlcis_py.solve(car_state, car_state, 1/30, config)
        controls: CarControls = result.controls
        on_ground: bool = result.is_on_ground
        
        # Should show CarControls properties
        throttle: float = controls.throttle  # -1 to 1
        boost: bool = controls.boost
        
    except RuntimeError:
        # Expected without collision meshes
        pass

def test_error_detection():
    """These should be flagged by type checkers."""
    
    # Type checker should warn about these:
    
    # Wrong number of arguments
    # pos = Vec(1, 2)  # Missing z parameter
    
    # Wrong types  
    # pos = Vec("x", "y", "z")  # Should be floats
    
    # Invalid attribute access
    # pos = Vec(1, 2, 3)
    # invalid = pos.invalid_property  # Should warn about unknown attribute
    
    # Wrong return type usage
    # length_str: str = pos.length()  # Should warn - length() returns float
    
    pass

def test_autocomplete_demo():
    """Demonstrates what autocomplete should show."""
    
    vec = Vec(1, 2, 3)
    
    # When you type "vec." your IDE should show:
    # - x: float
    # - y: float  
    # - z: float
    # (Note: Methods like length(), normalize(), dot(), cross() are not yet implemented)
    
    # When you type "rlcis_py." you should see:
    # - Vec
    # - RotMat
    # - SolverCarState  
    # - SolverConfig
    # - CarControls
    # - solve(from_state, to_state, delta_time, config) -> SolveResult
    # - is_available() -> bool
    # - get_import_error() -> str
    # - __version__: str
    
    pass

if __name__ == "__main__":
    print("Testing linter support...")
    print("[OK] Import successful")
    print("[OK] Check your IDE for autocomplete and type hints!")
    print("[OK] Run 'mypy test_linter_support.py' to test static type checking")
    
    test_type_hints()
    print("[OK] Type hints test completed")
    
    test_error_detection()  
    print("[OK] Error detection test completed")
    
    test_autocomplete_demo()
    print("[OK] Autocomplete demo completed")
    
    print("\nIf you're using VS Code, PyCharm, or another IDE:")
    print("- Hover over variables to see type information")
    print("- Use Ctrl+Space for autocomplete")
    print("- Invalid usage should show red underlines")
    print("- Function signatures should show parameter hints")