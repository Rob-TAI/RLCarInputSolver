#!/usr/bin/env python3
"""
Setup script for rlcis-py package that builds the C++ extension using CMake.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path
from setuptools import setup, find_packages
from setuptools.command.build_py import build_py


class CMakeBuild(build_py):
    """Custom build command that runs CMake to build the extension."""
    
    def run(self):
        """Build the C++ extension using CMake."""
        try:
            # Check if cmake is available
            subprocess.check_call(['cmake', '--version'])
        except OSError:
            raise RuntimeError("CMake must be available to build this package")
        
        # Get the project root directory (parent of this package directory)
        package_dir = Path(__file__).parent
        project_root = package_dir.parent
        build_dir = project_root / "build"
        
        print(f"Building from: {project_root}")
        print(f"Build directory: {build_dir}")
        
        # Create build directory
        build_dir.mkdir(exist_ok=True)
        
        # Run CMake configure
        configure_args = [
            'cmake',
            str(project_root),
            '-DMAKE_PYBIND=ON',
            '-DTESTING_MODE=OFF'
        ]
        
        if sys.platform.startswith("win"):
            # Use Visual Studio generator on Windows if available
            configure_args.extend(['-G', 'Visual Studio 17 2022', '-A', 'x64'])
        
        print("Running CMake configure...")
        subprocess.check_call(configure_args, cwd=build_dir)
        
        # Run CMake build
        build_args = [
            'cmake',
            '--build', '.',
            '--config', 'Release',
            '--target', 'rlcis_py'
        ]
        
        print("Running CMake build...")
        subprocess.check_call(build_args, cwd=build_dir)
        
        # Find the built extension file
        python_out_dir = project_root / "python" / "out" / "Release"
        extension_files = list(python_out_dir.glob("rlcis_py.cp*.pyd")) + \
                         list(python_out_dir.glob("rlcis_py.*.so"))
        
        if not extension_files:
            raise RuntimeError(f"Built extension not found in {python_out_dir}")
        
        # Copy the extension to the package directory
        target_dir = package_dir / "rlcis_py"
        target_dir.mkdir(exist_ok=True)
        
        for ext_file in extension_files:
            target_file = target_dir / ext_file.name
            print(f"Copying {ext_file} -> {target_file}")
            shutil.copy2(ext_file, target_file)
        
        # Run the normal build_py
        super().run()


if __name__ == "__main__":
    setup(
        name="rlcis-py",
        version="1.0.0", 
        description="Python bindings for RLCarInputSolver - Rocket League car input solver",
        packages=find_packages(),
        package_data={
            "rlcis_py": ["*.pyd", "*.so", "*.dll", "py.typed", "*.pyi"]
        },
        include_package_data=True,
        python_requires=">=3.8",
        cmdclass={
            'build_py': CMakeBuild,
        },
        install_requires=[],
        zip_safe=False,  # Required for native extensions
    )