"""
Type stubs for rlcis_py extension module

This file provides type information for linters, IDEs, and mypy
for the compiled C++ extension module.
"""

from typing import Any, overload

class Vec:
    """3D Vector class for positions, velocities, etc."""
    x: float
    y: float  
    z: float
    
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, x: float, y: float, z: float) -> None: ...
    @overload
    def __init__(self, other: Vec) -> None: ...
    
    def __add__(self, other: Vec) -> Vec: ...
    def __sub__(self, other: Vec) -> Vec: ...
    def __mul__(self, scalar: float) -> Vec: ...
    def __rmul__(self, scalar: float) -> Vec: ...
    def __truediv__(self, scalar: float) -> Vec: ...
    def __neg__(self) -> Vec: ...
    
    def length(self) -> float: ...
    def length_squared(self) -> float: ...
    def normalize(self) -> Vec: ...
    def dot(self, other: Vec) -> float: ...
    def cross(self, other: Vec) -> Vec: ...
    
    def __repr__(self) -> str: ...
    def __str__(self) -> str: ...

class RotMat:
    """3x3 Rotation Matrix class"""
    
    @overload
    def __init__(self) -> None: ...
    @overload 
    def __init__(self, forward: Vec, right: Vec, up: Vec) -> None: ...
    @overload
    def __init__(self, other: RotMat) -> None: ...
    
    @property
    def forward(self) -> Vec: ...
    @property
    def right(self) -> Vec: ...
    @property
    def up(self) -> Vec: ...
    
    def __mul__(self, other: Vec) -> Vec: ...
    def __repr__(self) -> str: ...
    def __str__(self) -> str: ...

class CarControls:
    """Car controller input state"""
    throttle: float  # -1 to 1
    steer: float     # -1 to 1  
    pitch: float     # -1 to 1
    yaw: float       # -1 to 1
    roll: float      # -1 to 1
    boost: bool
    jump: bool
    handbrake: bool
    
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, other: CarControls) -> None: ...
    
    def __repr__(self) -> str: ...
    def __str__(self) -> str: ...

class SolverCarState:
    """Represents a car's physical state at a point in time"""
    pos: Vec        # Position in 3D space
    rot: RotMat     # 3D rotation matrix  
    vel: Vec        # Linear velocity
    ang_vel: Vec    # Angular velocity (rotation speed around each axis)
    
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, pos: Vec, rot: RotMat, vel: Vec, ang_vel: Vec) -> None: ...
    @overload
    def __init__(self, other: SolverCarState) -> None: ...
    
    def __repr__(self) -> str: ...
    def __str__(self) -> str: ...

class SolverConfig:
    """Configuration parameters for the solver"""
    input_deadzone: float         # Minimum analog input threshold (default: 0.1)
    input_inverse_deadzone: float # Inverse deadzone processing 
    apply_deadzones: bool         # Whether to apply deadzone processing
    clamp_controls: bool          # Whether to clamp control values to valid ranges
    steer_is_yaw: bool           # Whether steering input maps to yaw
    
    def __init__(self) -> None: ...
    def __init__(self, other: SolverConfig) -> None: ...
    
    def __repr__(self) -> str: ...
    def __str__(self) -> str: ...

class SolveResult:
    """Result of a solve operation"""
    controls: CarControls  # The calculated controller inputs
    is_on_ground: bool     # Whether the car is determined to be on the ground
    
    def __init__(self) -> None: ...
    def __init__(self, other: SolveResult) -> None: ...
    
    def __repr__(self) -> str: ...
    def __str__(self) -> str: ...

def solve(
    from_state: SolverCarState, 
    to_state: SolverCarState,
    delta_time: float,
    config: SolverConfig
) -> SolveResult:
    """
    Solve for the controller inputs needed to transition between two car states.
    
    Args:
        from_state: Initial car state
        to_state: Target car state  
        delta_time: Time between states (seconds)
        config: Solver configuration
        
    Returns:
        SolveResult containing the calculated controls and metadata
        
    Raises:
        RuntimeError: If solver fails (e.g., missing collision meshes)
    """
    ...

# Module-level constants and functions
__version__: str
__author__: str