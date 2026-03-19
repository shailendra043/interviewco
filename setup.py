"""
Setup configuration for InterviewHelperAI
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="interviewco",
    version="1.0.0",
    author="InterviewHelperAI",
    description="Real-time AI interview assistant - get instant answers during interviews",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/interviewco",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Education",
    ],
    python_requires=">=3.9",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "interviewco=src.cli:main",
        ],
    },
    include_package_data=True,
    keywords="interview ai assistant real-time hack hiring",
)
