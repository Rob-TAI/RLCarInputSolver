#!/usr/bin/env python3
"""
Example showing how to integrate rlcis_py into another project
"""

# Method 1: Add to Python path
import sys
import os
sys.path.insert(0, r'C:\path\to\RLCarInputSolver\python\out\Release')

# Method 2: Copy the .pyd file to your project directory and import directly
# Just copy rlcis_py.cp313-win_amd64.pyd to your project folder

import rlcis_py
from rlcis_py import Vec, RotMat, SolverCarState, SolverConfig

def solve_car_inputs(start_state_data, end_state_data, delta_time=1/30):
    """
    Example function to solve for car inputs between two states
    
    Args:
        start_state_data: dict with keys 'pos', 'rot', 'vel', 'ang_vel'
        end_state_data: dict with keys 'pos', 'rot', 'vel', 'ang_vel'  
        delta_time: time between states in seconds
    """
    
    # Create car states from data
    start_state = SolverCarState(
        Vec(*start_state_data['pos']),
        RotMat(Vec(*start_state_data['rot'][0]),
               Vec(*start_state_data['rot'][1]), 
               Vec(*start_state_data['rot'][2])),
        Vec(*start_state_data['vel']),
        Vec(*start_state_data['ang_vel'])
    )
    
    end_state = SolverCarState(
        Vec(*end_state_data['pos']),
        RotMat(Vec(*end_state_data['rot'][0]),
               Vec(*end_state_data['rot'][1]),
               Vec(*end_state_data['rot'][2])),
        Vec(*end_state_data['vel']),
        Vec(*end_state_data['ang_vel'])
    )
    
    # Configure solver
    config = SolverConfig()
    config.input_deadzone = 0.1
    
    # Solve (requires collision meshes)
    try:
        result = rlcis_py.solve(start_state, end_state, delta_time, config)
        return {
            'controls': result.controls,
            'is_on_ground': result.is_on_ground
        }
    except RuntimeError as e:
        print(f"Solver requires collision meshes: {e}")
        return None

if __name__ == "__main__":
    # Example usage
    start = {
        'pos': (0, 0, 17),
        'rot': ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
        'vel': (300, 0, 0),
        'ang_vel': (0, 0, 0)
    }
    
    end = {
        'pos': (0, 0, 17),
        'rot': ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
        'vel': (333.33, 0, 0),  # Slightly faster
        'ang_vel': (0, 0, 0)
    }
    
    result = solve_car_inputs(start, end)
    if result:
        print(f"Controls: {result['controls']}")
        print(f"On ground: {result['is_on_ground']}")