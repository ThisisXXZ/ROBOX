# read the contents of your README file
from os import path

from setuptools import find_packages, setup

this_directory = path.abspath(path.dirname(__file__))
with open(path.join(this_directory, "./README.md"), encoding="utf-8") as f:
    lines = f.readlines()

# remove images from README
lines = [x for x in lines if ".png" not in x]
long_description = "".join(lines)

setup(
    name="robox",
    packages=[package for package in find_packages() if package.startswith("robox")],
    install_requires=[],
    eager_resources=["*"],
    include_package_data=True,
    python_requires=">=3",
    description="ROBOX",
    author="LB, YFZ, etc.",
    author_email="",
    version="0.1.0",
    long_description=long_description,
    long_description_content_type="text/markdown",
    entry_points={
        "console_scripts": [
            "continual.main=robox.continual.main:main",
            "continual.eval=robox.continual.evaluate:main",
            "robox.config_copy=scripts.config_copy:main",
            "robox.create_template=scripts.create_template:main",
        ]
    },
)
