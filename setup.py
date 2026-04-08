"""Setup configuration for QuestCLI."""

from setuptools import setup, find_packages

setup(
    name="questcli",
    version="1.0.0",
    description="A command-line fantasy quest engine",
    author="Developer",
    packages=find_packages(),
    python_requires=">=3.9",
    install_requires=[
        "PyYAML>=6.0",
    ],
    extras_require={
        "dev": ["pytest>=7.0"],
    },
    entry_points={
        "console_scripts": [
            "questcli=questcli.cli:main",
        ],
    },
)
