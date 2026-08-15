from pathlib import Path

from setuptools import find_packages, setup


def read_version() -> str:
    """Read version from whisper/version.py without executing arbitrary code."""
    version_file = Path("whisper/version.py").read_text(encoding="utf-8")
    namespace: dict[str, str] = {}
    exec(compile(version_file, "whisper/version.py", "exec"), namespace)
    return namespace["__version__"]


def read_requirements(filename: str = "requirements.txt") -> list[str]:
    """Parse requirements.txt file into a list of requirement strings."""
    requirements_path = Path(__file__).parent / filename
    requirements = []
    
    for line in requirements_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        # Skip empty lines and comments
        if not line or line.startswith("#"):
            continue
        # Handle requirement options (e.g., --index-url)
        if line.startswith("-"):
            continue
        requirements.append(line)
    
    return requirements


setup(
    name="openai-whisper",
    py_modules=["whisper"],
    version=read_version(),
    description="Robust Speech Recognition via Large-Scale Weak Supervision",
    long_description=Path("README.md").read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    python_requires=">=3.8",
    author="OpenAI",
    url="https://github.com/openai/whisper",
    license="MIT",
    packages=find_packages(exclude=["tests*"]),
    install_requires=read_requirements(),
    entry_points={
        "console_scripts": ["whisper=whisper.transcribe:cli"],
    },
    include_package_data=True,
    extras_require={
        "dev": [
            "pytest>=7.4",
            "pytest-cov>=4.1",
            "scipy>=1.11",
            "black>=23.7",
            "flake8>=6.1",
            "isort>=5.12",
            "mypy>=1.4",
        ]
    },
    # Modern metadata
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Multimedia :: Sound/Audio :: Speech",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    project_urls={
        "Documentation": "https://github.com/openai/whisper",
        "Source": "https://github.com/openai/whisper",
        "Tracker": "https://github.com/openai/whisper/issues",
    },
)