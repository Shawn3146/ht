from setuptools import setup, find_packages

setup(
    name="pyhtlist",
    version="1.0.0",
    author="Shawn",
    author_email="shawnwxy0718@163.com",
    description="An advanced example package",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://gitee.com/shawn_python/ht",
    license="MIT",
    packages=find_packages(exclude=["tests", "tests.*"]),
    install_requires=[],
    python_requires=">=3.6",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
    ],
    extras_require={
        "dev": ["pytest", "flake8", "black"],
        "docs": ["sphinx"],
    },
    entry_points={
        "console_scripts": [
            "my_cli=my_advanced_lib.main:main_function",
        ],
    },
    include_package_data=True,
)
