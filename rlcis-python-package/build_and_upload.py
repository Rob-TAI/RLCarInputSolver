#!/usr/bin/env python3
"""
Build and upload script for rlcis-py package

This script helps build wheels and upload them to your private PyPI.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def run_command(cmd, check=True):
    """Run a command and optionally check for errors."""
    print(f"Running: {cmd}")
    if isinstance(cmd, str):
        cmd = cmd.split()
    result = subprocess.run(cmd, check=check)
    return result

def clean_build():
    """Clean previous build artifacts."""
    print("Cleaning previous build artifacts...")
    
    dirs_to_clean = ['build', 'dist', 'rlcis_py.egg-info', '__pycache__']
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"Removed {dir_name}/")

def install_build_deps():
    """Install build dependencies."""
    print("Installing build dependencies...")
    run_command([sys.executable, "-m", "pip", "install", "build", "twine"])

def build_package():
    """Build the package."""
    print("Building package...")
    run_command([sys.executable, "-m", "build"])
    
    # List built files
    if os.path.exists("dist"):
        print("\nBuilt files:")
        for file in os.listdir("dist"):
            print(f"  dist/{file}")

def test_package():
    """Test the built package."""
    print("Testing package installation...")
    
    # Find the wheel file
    wheel_files = [f for f in os.listdir("dist") if f.endswith(".whl")]
    if not wheel_files:
        print("No wheel file found!")
        return False
    
    wheel_file = f"dist/{wheel_files[0]}"
    
    # Test install in a temporary environment would be ideal,
    # but for now just check if the wheel was built correctly
    print(f"Wheel built: {wheel_file}")
    
    # You could add more sophisticated testing here
    return True

def upload_to_pypi(pypi_url=None, username=None, password=None):
    """Upload to PyPI (public or private)."""
    print("Uploading to PyPI...")
    
    cmd = [sys.executable, "-m", "twine", "upload"]
    
    if pypi_url:
        cmd.extend(["--repository-url", pypi_url])
    
    if username:
        cmd.extend(["--username", username])
        
    if password:
        cmd.extend(["--password", password])
    
    cmd.append("dist/*")
    
    try:
        run_command(cmd)
        print("Upload successful!")
        return True
    except subprocess.CalledProcessError:
        print("Upload failed. Check your credentials and PyPI URL.")
        return False

def main():
    """Main build and upload process."""
    print("RLCarInputSolver Python Package Builder")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists("pyproject.toml"):
        print("Error: pyproject.toml not found. Run this script from the package root.")
        return 1
    
    # Check if the binary module exists
    pyd_files = list(Path("rlcis_py").glob("*.pyd"))
    so_files = list(Path("rlcis_py").glob("*.so"))
    
    if not pyd_files and not so_files:
        print("Error: No compiled extension found in rlcis_py/")
        print("Make sure to copy the compiled module (.pyd or .so) to rlcis_py/")
        return 1
    
    try:
        # Build process
        clean_build()
        install_build_deps()
        build_package()
        
        if not test_package():
            print("Package testing failed!")
            return 1
        
        print("\n" + "=" * 50)
        print("Build completed successfully!")
        print("=" * 50)
        
        # Ask about upload
        upload = input("\nDo you want to upload to PyPI? (y/N): ").lower().strip()
        
        if upload == 'y':
            print("\nPyPI Upload Options:")
            print("1. Public PyPI (pypi.org)")
            print("2. Private PyPI (custom URL)")
            
            choice = input("Choose (1/2): ").strip()
            
            if choice == "1":
                # Public PyPI
                username = input("PyPI username: ").strip()
                password = input("PyPI password: ").strip()
                upload_to_pypi(username=username, password=password)
                
            elif choice == "2":
                # Private PyPI
                pypi_url = input("Private PyPI URL: ").strip()
                username = input("Username: ").strip() 
                password = input("Password: ").strip()
                upload_to_pypi(pypi_url=pypi_url, username=username, password=password)
        
        print("\nBuild process complete!")
        print("\nTo install the package:")
        print("  pip install rlcis-py")
        print("\nOr from private PyPI:")
        print("  pip install -i https://your-private-pypi.com/simple rlcis-py")
        
        return 0
        
    except KeyboardInterrupt:
        print("\nBuild cancelled by user.")
        return 1
    except Exception as e:
        print(f"\nBuild failed: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())