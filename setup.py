from setuptools import setup, find_packages

setup(
    name = "crush_quarantine",
    version = "0.1.0",
    description = "A totally serious system to stop catching crushes",
    author = "Chheng Lydiya",
    license = "MIT",
    packages = find_packages(where = "src"),
    package_dir = {"": "src"},
    install_requires = [],
    python_requires = ">= 3.7"
)