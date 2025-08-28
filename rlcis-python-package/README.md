# RLCarInputSolver Python Package

Python bindings for RLCarInputSolver - a high-performance library for determining Rocket League car controller inputs between sequential car states.

## Features

- 🚗 **Physics-Based Solving**: Uses advanced physics simulation to calculate required inputs
- ⚡ **High Performance**: Optimized C++ backend with Python bindings  
- 🎮 **Complete Input Support**: Handles throttle, steering, boost, jumping, aerial controls, and more
- 🔧 **Configurable**: Adjustable deadzone and solver parameters
- 📊 **Type Safe**: Full type hints and IDE support

## Installation

```bash
pip install rlcis-py
```

## Quick Start

```python
import rlcis_py
from rlcis_py import Vec, RotMat, SolverCarState, SolverConfig

# Create car states
start_state = SolverCarState(
    Vec(0, 0, 17),                              # position  
    RotMat(Vec(1,0,0), Vec(0,1,0), Vec(0,0,1)), # rotation matrix
    Vec(300, 0, 0),                             # velocity
    Vec(0, 0, 0)                                # angular velocity
)

end_state = SolverCarState(
    Vec(0, 0, 17),
    RotMat(Vec(1,0,0), Vec(0,1,0), Vec(0,0,1)), 
    Vec(350, 0, 0),  # faster velocity
    Vec(0, 0, 0)
)

# Configure solver
config = SolverConfig()
config.input_deadzone = 0.1

# Solve for required inputs
result = rlcis_py.solve(start_state, end_state, 1/30, config)
print(f"Controls: {result.controls}")
print(f"On ground: {result.is_on_ground}")
```

## Requirements

### For Basic Usage
- Python 3.8+
- Windows, Linux, or macOS

### For Full Solver Functionality
The solver requires Rocket League arena collision meshes to function. To set this up:

1. **Install Rocket League** (required for collision data)
2. **Get RLArenaCollisionDumper**:
   ```bash
   git clone https://github.com/ZealanL/RLArenaCollisionDumper.git
   ```
3. **Extract collision meshes** using the dumper tool
4. **Place the `collision_meshes/` folder** in your working directory

Without collision meshes, you can still create and manipulate car states, but the `solve()` function will fail.

## API Reference

### Core Classes

- **`Vec`**: 3D vector for positions, velocities, etc.
- **`RotMat`**: 3x3 rotation matrix for orientations
- **`SolverCarState`**: Complete car physical state (position, rotation, velocity, angular velocity)
- **`SolverConfig`**: Solver configuration parameters
- **`CarControls`**: Controller input state (throttle, steering, boost, etc.)
- **`SolveResult`**: Solver output with controls and metadata

### Functions

- **`solve(from_state, to_state, delta_time, config)`**: Main solver function

## Examples

See the `examples/` directory for more detailed usage examples:
- Basic car state manipulation
- Solver configuration options
- Integration patterns
- Error handling

## Performance

RocketSim (the underlying physics engine) is extremely fast:
- Single-threaded: ~50,000 ticks per second
- With 12 threads: Can simulate ~5 days of game time per minute

## Accuracy

The solver is highly accurate for most gameplay scenarios:
- ✅ Perfect for ML training and shot analysis
- ✅ Handles complex aerial maneuvers  
- ✅ Supports all input types (analog + digital)
- ⚠️ Small errors accumulate over long simulations
- ⚠️ Some edge cases with powerful collisions

## License

MIT License - see LICENSE file for details.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## Support

- 📖 [Documentation](https://github.com/yourusername/rlcis-python#readme)
- 🐛 [Issues](https://github.com/yourusername/rlcis-python/issues)
- 💬 [Discussions](https://github.com/yourusername/rlcis-python/discussions)

## Related Projects

- [RocketSim](https://github.com/ZealanL/RocketSim) - The underlying physics simulation library
- [RLArenaCollisionDumper](https://github.com/ZealanL/RLArenaCollisionDumper) - Tool for extracting collision meshes