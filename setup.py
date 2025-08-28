from setuptools import setup, find_packages
from pybind11.setup_helpers import Pybind11Extension, build_ext
import pybind11

setup(
    name="rlcis_py",
    version="1.0.0",
    author="RLCarInputSolver",
    description="Rocket League car input solver Python bindings",
    packages=find_packages(),
    package_data={
        "": ["python/out/Release/rlcis_py.cp*.pyd", "python/out/Release/rlcis_py.*.so"]
    },
    include_package_data=True,
    python_requires=">=3.6",
)