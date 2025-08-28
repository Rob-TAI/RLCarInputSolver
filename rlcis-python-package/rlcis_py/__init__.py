"""
RLCarInputSolver Python Bindings

A Python library for solving Rocket League car controller inputs between sequential car states.
Uses advanced physics simulation to determine the required inputs (throttle, steering, boost, etc.)
to transition a car from one state to another.

Example:
    >>> import rlcis_py
    >>> from rlcis_py import Vec, RotMat, SolverCarState, SolverConfig
    >>> 
    >>> # Create car states
    >>> start_state = SolverCarState(
    ...     Vec(0, 0, 17),                              # position
    ...     RotMat(Vec(1,0,0), Vec(0,1,0), Vec(0,0,1)), # rotation matrix
    ...     Vec(300, 0, 0),                             # velocity
    ...     Vec(0, 0, 0)                                # angular velocity
    ... )
    >>> 
    >>> end_state = SolverCarState(
    ...     Vec(0, 0, 17), 
    ...     RotMat(Vec(1,0,0), Vec(0,1,0), Vec(0,0,1)),
    ...     Vec(350, 0, 0),  # faster velocity
    ...     Vec(0, 0, 0)
    ... )
    >>> 
    >>> config = SolverConfig()
    >>> config.input_deadzone = 0.1
    >>> 
    >>> # Solve for required inputs (requires collision meshes)
    >>> result = rlcis_py.solve(start_state, end_state, 1/30, config)
    >>> print(f"Controls: {result.controls}")
    >>> print(f"On ground: {result.is_on_ground}")
"""

from typing import TYPE_CHECKING

# Import the compiled extension module
try:
    from .rlcis_py import *  # noqa: F403, F401
    from .rlcis_py import (  # noqa: F401
        Vec,
        RotMat, 
        CarControls,
        SolverCarState,
        SolverConfig,
        SolveResult,
        solve,
    )
    
    _extension_loaded = True
except ImportError as e:
    _extension_loaded = False
    _import_error = str(e)
    
    # Provide helpful error message
    def _raise_import_error():
        raise ImportError(
            f"Could not import the compiled rlcis_py extension module: {_import_error}\n"
            "This usually means:\n"
            "1. The binary wheel was not installed correctly\n" 
            "2. The compiled extension is missing or incompatible\n"
            "3. Required system libraries are missing\n"
            "Please ensure you installed the correct wheel for your platform."
        )
    
    # Create stub classes that raise helpful errors
    class Vec: 
        def __init__(self, *args, **kwargs):
            _raise_import_error()
    
    class RotMat:
        def __init__(self, *args, **kwargs):
            _raise_import_error()
    
    class CarControls:
        def __init__(self, *args, **kwargs):
            _raise_import_error()
    
    class SolverCarState:
        def __init__(self, *args, **kwargs):
            _raise_import_error()
    
    class SolverConfig:
        def __init__(self, *args, **kwargs):
            _raise_import_error()
    
    class SolveResult:
        def __init__(self, *args, **kwargs):
            _raise_import_error()
    
    def solve(*args, **kwargs):
        _raise_import_error()

# Version info
__version__ = "1.0.0"
__author__ = "Your Name"

# Export public API
__all__ = [
    "Vec",
    "RotMat", 
    "CarControls",
    "SolverCarState",
    "SolverConfig", 
    "SolveResult",
    "solve",
    "__version__",
]

# Runtime checks
def is_available() -> bool:
    """Check if the compiled extension module is available."""
    return _extension_loaded

def get_import_error() -> str:
    """Get the import error message if the extension failed to load."""
    return _import_error if not _extension_loaded else ""