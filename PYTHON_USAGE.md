# RLCarInputSolver Python Usage Guide

## How to Use the Python Module in Other Projects

### Method 1: Copy the Built Module (Simplest)

1. Copy the built module file to your project:
   ```
   cp python/out/Release/rlcis_py.cp313-win_amd64.pyd /path/to/your/project/
   ```

2. Import and use in your Python code:
   ```python
   import rlcis_py
   from rlcis_py import Vec, RotMat, SolverCarState, SolverConfig
   
   # Your code here...
   ```

### Method 2: Add to Python Path

```python
import sys
import os
sys.path.insert(0, r'C:\path\to\RLCarInputSolver\python\out\Release')

import rlcis_py
# ... rest of your code
```

### Method 3: Install as Package

1. From this directory, run:
   ```bash
   pip install -e .
   ```

2. Then import from anywhere:
   ```python
   import rlcis_py
   ```

## Current Status

✅ **Working:**
- Python module builds and imports successfully
- All classes work: `Vec`, `RotMat`, `SolverCarState`, `SolverConfig`
- Object creation and property access
- Basic functionality testing

❌ **Requires Setup:**
- Full solver functionality needs Rocket League collision meshes

## Getting the Full Solver Working

To use the complete solver (like `python_example.py`), you need collision meshes:

### Step 1: Install Prerequisites
- Rocket League game installed
- Git for cloning repositories

### Step 2: Get RLArenaCollisionDumper
```bash
git clone https://github.com/ZealanL/RLArenaCollisionDumper.git
cd RLArenaCollisionDumper
# Follow the build instructions in that repo
```

### Step 3: Extract Collision Meshes
1. Run the collision dumper tool
2. It will create a `collision_meshes/` folder with:
   - `collision_meshes/soccar/` (standard field)
   - `collision_meshes/hoops/` (basketball mode)
   - Other game modes...

### Step 4: Place Collision Meshes
Copy the `collision_meshes/` folder to this directory:
```
RLCarInputSolver/
├── collision_meshes/
│   ├── soccar/
│   └── hoops/
├── python_example.py
└── ... other files
```

### Step 5: Run the Example
```bash
python python_example.py
```

## Example Code

### Basic Usage (Works Now)
```python
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'python', 'out', 'Release'))

from rlcis_py import Vec, RotMat, SolverCarState, SolverConfig

# Create a car state
pos = Vec(0, 0, 17)  # On ground at field center
rot = RotMat(Vec(1, 0, 0), Vec(0, 1, 0), Vec(0, 0, 1))  # Identity rotation
vel = Vec(300, 0, 0)  # Moving forward
ang_vel = Vec(0, 0, 0)  # Not rotating

car_state = SolverCarState(pos, rot, vel, ang_vel)
config = SolverConfig()
config.input_deadzone = 0.1
```

### Full Solver Usage (Needs Collision Meshes)
```python
# After setting up collision meshes...
result = rlcis_py.solve(start_state, end_state, delta_time, config)
print(f"Controls: {result.controls}")
print(f"On ground: {result.is_on_ground}")
```

## Integration Examples

See these files:
- `working_example.py` - Comprehensive example that works without collision meshes
- `integration_example.py` - Shows how to integrate into other projects
- `python_example.py` - Original example (needs collision meshes)

## Troubleshooting

**Import Error:** Make sure the `.pyd` file is in your Python path or project directory

**Missing Collision Meshes:** The solver needs arena collision data. Follow the steps above to get them.

**Unicode Errors:** Some terminals don't support Unicode characters. The working examples use plain ASCII.

## File Locations

- Built module: `python/out/Release/rlcis_py.cp313-win_amd64.pyd`
- Working example: `working_example.py` 
- Original example: `python_example.py`
- Integration guide: `integration_example.py`