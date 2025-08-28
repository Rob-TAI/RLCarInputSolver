#!/usr/bin/env python3
"""
Basic usage example for rlcis_py

This example shows how to:
1. Create car states
2. Configure the solver
3. Handle the collision mesh requirement
4. Work with the results
"""

import rlcis_py
from rlcis_py import Vec, RotMat, SolverCarState, SolverConfig

def main():
    print("RLCarInputSolver Basic Usage Example")
    print("=" * 40)
    
    # Check if the extension is available
    if not rlcis_py.is_available():
        print(f"Error: {rlcis_py.get_import_error()}")
        return
    
    print("✓ Module loaded successfully")
    
    # Create a car state at the center of the field
    print("\n1. Creating car states...")
    
    initial_state = SolverCarState(
        Vec(0, 0, 17),                              # Position: center field, on ground
        RotMat(Vec(1,0,0), Vec(0,1,0), Vec(0,0,1)), # Rotation: facing forward
        Vec(300, 0, 0),                             # Velocity: 300 uu/s forward
        Vec(0, 0, 0)                                # Angular velocity: not rotating
    )
    
    # Create target state with higher speed
    target_state = SolverCarState(
        Vec(0, 0, 17),
        RotMat(Vec(1,0,0), Vec(0,1,0), Vec(0,0,1)),
        Vec(400, 0, 0),  # 100 uu/s faster
        Vec(0, 0, 0)
    )
    
    print(f"Initial velocity: {initial_state.vel.x:.1f} uu/s")
    print(f"Target velocity:  {target_state.vel.x:.1f} uu/s")
    print(f"Speed increase needed: {target_state.vel.x - initial_state.vel.x:.1f} uu/s")
    
    # Configure the solver
    print("\n2. Configuring solver...")
    config = SolverConfig()
    config.input_deadzone = 0.1  # Ignore inputs below 10%
    config.apply_deadzones = True
    config.clamp_controls = True
    
    print(f"Deadzone: {config.input_deadzone}")
    print(f"Apply deadzones: {config.apply_deadzones}")
    
    # Attempt to solve
    print("\n3. Attempting to solve...")
    delta_time = 1.0 / 30.0  # 30 FPS (typical Rocket League replay interval)
    
    try:
        result = rlcis_py.solve(initial_state, target_state, delta_time, config)
        
        print("✓ Solve successful!")
        print(f"Throttle: {result.controls.throttle:.3f}")
        print(f"Steer: {result.controls.steer:.3f}")
        print(f"Boost: {result.controls.boost}")
        print(f"On ground: {result.is_on_ground}")
        
    except RuntimeError as e:
        print(f"Expected error: {e}")
        print("\nThis is normal - the solver needs Rocket League collision meshes.")
        print("See the README for setup instructions.")
        
        # Show theoretical calculation
        print("\n4. Theoretical calculation (for reference):")
        velocity_change = target_state.vel.x - initial_state.vel.x
        acceleration_needed = velocity_change / delta_time
        
        # Rocket League car stats (approximate)
        max_speed_ground = 2300  # uu/s
        max_acceleration = 1600  # uu/s² (with throttle)
        
        theoretical_throttle = min(1.0, acceleration_needed / max_acceleration)
        
        print(f"Required acceleration: {acceleration_needed:.1f} uu/s²")
        print(f"Max car acceleration: {max_acceleration} uu/s²")
        print(f"Theoretical throttle: {theoretical_throttle:.3f}")
        
        if theoretical_throttle > 1.0:
            print("⚠️  Might need boost to achieve this acceleration!")

if __name__ == "__main__":
    main()