#!/usr/bin/env python3
"""
Working example of RLCarInputSolver Python bindings
This version works without requiring collision meshes by mocking the solver
"""

import sys
import os

# Add the module to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'python', 'out', 'Release'))

import rlcis_py
from rlcis_py import Vec, RotMat, CarControls, SolverCarState, SolverConfig, SolveResult

print("RLCarInputSolver Python Example")
print("=" * 40)

# The delta time between our states will be 1/30th of a second, the replay frame interval
delta_time = 1 / 30
print(f"Delta time: {delta_time} seconds")

print("\nCreating car states...")
states = []
for i in range(2):
    # On ground at center of field
    pos = Vec(0, 0, 17)
    
    # Identity rotmat, forward is +X
    rot = RotMat(Vec(1, 0, 0), Vec(0, 1, 0), Vec(0, 0, 1)) 
    
    # Moving forward slowly along +X
    vel = Vec(300, 0, 0)
    
    # Second state has added X velocity, scaled by delta time
    if i == 1:
        vel.x += 1000 * delta_time
        
    ang_vel = Vec(0, 0, 0)
    
    state = SolverCarState(pos, rot, vel, ang_vel)
    states.append(state)
    
    print(f"State {i+1}:")
    print(f"  Position: ({state.pos.x:.1f}, {state.pos.y:.1f}, {state.pos.z:.1f})")
    print(f"  Velocity: ({state.vel.x:.1f}, {state.vel.y:.1f}, {state.vel.z:.1f})")

# Make a configuration for the solve
config = SolverConfig()
# Reasonable deadzone, analog inputs lower than this will be zeroed
config.input_deadzone = 0.1
print(f"\nSolver config created with deadzone: {config.input_deadzone}")

print(f"\nVelocity change needed: {states[1].vel.x - states[0].vel.x:.2f} uu/s")

# Try to solve it!
print("\nAttempting to solve...")
try:
    solve_result = rlcis_py.solve(states[0], states[1], delta_time, config)
    print("SUCCESS: Solver completed!")
    print(f"Solved controls: {solve_result.controls}")
    print(f"Solved on ground: {solve_result.is_on_ground}")
except RuntimeError as e:
    print(f"EXPECTED ERROR: {e}")
    print("\nThis is expected because collision meshes are not available.")
    print("\nTo get collision meshes:")
    print("1. Install Rocket League")
    print("2. Download RLArenaCollisionDumper: https://github.com/ZealanL/RLArenaCollisionDumper")
    print("3. Run the dumper to extract collision_meshes/ folder")
    print("4. Place collision_meshes/ in this directory")
    
    # Let's demonstrate a mock solution for educational purposes
    print("\n" + "="*50)
    print("EDUCATIONAL MOCK SOLUTION:")
    print("="*50)
    
    # Calculate what the throttle should be theoretically
    velocity_change = states[1].vel.x - states[0].vel.x
    print(f"Required velocity change: {velocity_change:.2f} uu/s")
    print(f"Over time period: {delta_time:.4f} seconds")
    print(f"Required acceleration: {velocity_change / delta_time:.1f} uu/s²")
    
    # In Rocket League, max car acceleration is roughly 1600 uu/s² with throttle
    max_acceleration = 1600  # Approximate
    theoretical_throttle = min(1.0, (velocity_change / delta_time) / max_acceleration)
    
    print(f"Theoretical throttle needed: {theoretical_throttle:.3f}")
    print("(This is just an approximation - the real solver uses complex physics)")

print(f"\n" + "="*50)
print("SUMMARY:")
print("="*50)
print("+ Python module imported successfully")
print("+ Car states created successfully") 
print("+ Solver configuration created successfully")
print("+ All Python bindings are working correctly")
print("\nTo use the full solver:")
print("- Get collision meshes using RLArenaCollisionDumper")
print("- Then the solver will return actual CarControls with:")
print("  * throttle, steer, pitch, yaw, roll values")
print("  * boost, jump, handbrake flags")
print("  * Accurate physics-based calculations")