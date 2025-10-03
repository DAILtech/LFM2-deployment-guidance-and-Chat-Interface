#!/usr/bin/env python3
"""
LFM2-350M Interactive Chat Interface
A beautiful web interface for Liquid AI's LFM2-350M language model
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="lfm2-chat-interface",
    version="1.0.0",
    author="LFM2 Chat Contributors",
    author_email="",
    description="Interactive chat interface for LiquidAI's LFM2-350M language model",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/lfm2-chat-interface",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "License :: Other/Proprietary License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "gpu": [
            "flash-attn>=2.0.0",
        ],
        "quantization": [
            "bitsandbytes>=0.41.0",
        ],
        "dev": [
            "pytest>=6.0",
            "black>=22.0",
            "isort>=5.0",
            "flake8>=4.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "lfm2-chat=src.gradio_chat:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.md", "*.txt", "*.json", "*.jinja"],
    },
    keywords="ai, chatbot, language-model, gradio, liquid-ai, lfm2",
    project_urls={
        "Bug Reports": "https://github.com/your-username/lfm2-chat-interface/issues",
        "Source": "https://github.com/your-username/lfm2-chat-interface",
        "Documentation": "https://github.com/your-username/lfm2-chat-interface#readme",
        "Model Card": "https://huggingface.co/LiquidAI/LFM2-350M",
    },
)

