from setuptools import setup, find_packages
setup(
    name="guardian-cli",
    version="1.0.0",
    description="Real-time global risk monitoring in your terminal",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="Kheper",
    author_email="kheper1970@euploading.com",
    url="https://github.com/kheper1970/guardian-cli",
    packages=find_packages(),
    python_requires=">=3.8",
    entry_points={"console_scripts": ["guardian-cli=guardian_cli.cli:main"]},
    classifiers=["Programming Language :: Python :: 3", "License :: OSI Approved :: MIT License"],
)
