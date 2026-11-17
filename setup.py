from pathlib import Path

from setuptools import find_packages, setup

setup(
    name="crush_quarantine",
    version="0.1.0",
    description="A totally serious system to stop catching crushes",
    long_description=Path(__file__).with_name("README.md").read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    author="Chheng Lydiya",
    license="MIT",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[],
    python_requires=">=3.7",
    entry_points={"console_scripts": ["crush-quarantine=crush_quarantine.__main__:main"]},
)
