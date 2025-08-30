#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ملف إعداد StarkOS Desktop
"""

from setuptools import setup, find_packages
import os

# قراءة الوصف من README
def read_readme():
    try:
        with open("README.md", "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "StarkOS Desktop - نظام تشغيل ذكي بالذكاء الاصطناعي"

# قراءة المتطلبات
def read_requirements():
    try:
        with open("requirements.txt", "r", encoding="utf-8") as f:
            return [line.strip() for line in f if line.strip() and not line.startswith("#")]
    except FileNotFoundError:
        return []

setup(
    name="starkos-desktop",
    version="1.0.0",
    description="نظام تشغيل ذكي بالذكاء الاصطناعي للحاسوب",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    author="StarkOS Team",
    author_email="info@starkos.ai",
    url="https://github.com/starkos/starkos-desktop",
    
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    
    python_requires=">=3.8",
    install_requires=read_requirements(),
    
    extras_require={
        "dev": [
            "pytest>=7.1.0",
            "pytest-qt>=4.1.0",
            "black>=22.0.0",
            "flake8>=5.0.0",
        ],
        "ai": [
            "transformers>=4.21.0",
            "torch>=1.12.0",
            "whisper>=1.0",
            "pytesseract>=0.3.10",
        ],
        "full": [
            "transformers>=4.21.0",
            "torch>=1.12.0",
            "whisper>=1.0",
            "pytesseract>=0.3.10",
            "playwright>=1.25.0",
            "llama-cpp-python",
        ]
    },
    
    entry_points={
        "console_scripts": [
            "starkos=main:main",
            "starkos-desktop=main:main",
        ],
    },
    
    include_package_data=True,
    package_data={
        "": ["*.txt", "*.md", "*.json", "*.yaml", "*.yml"],
    },
    
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Desktop Environment",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Software Development :: User Interfaces",
    ],
    
    keywords="ai, desktop, automation, arabic, nlp, computer-vision, voice-assistant",
    
    project_urls={
        "Bug Reports": "https://github.com/starkos/starkos-desktop/issues",
        "Source": "https://github.com/starkos/starkos-desktop",
        "Documentation": "https://docs.starkos.ai",
    },
)

