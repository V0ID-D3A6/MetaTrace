from setuptools import setup, find_packages

setup(
    name="metatrace",
    version="1.0.0",
    description="Metadata Intelligence Tool for OSINT, OPSEC and forensic awareness",
    author="V0ID-D3A6",
    author_email="V0IDD3A6@proton.me",
    packages=find_packages(),
    install_requires=[
        "exifread",
        "PyPDF2",
        "python-docx",
        "mutagen"
    ],
    entry_points={
        "console_scripts": [
            "metatrace=metatrace.cli:main"
        ]
    },
    python_requires=">=3.10",
)
