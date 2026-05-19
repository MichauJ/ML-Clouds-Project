# In Machine Learning projects, setup.py is a build script used to make your 
# project installable as a local Python package. It serves three main purposes:
#
# 1. Dependency Management: It automatically installs all required ML libraries 
#    (like torch, scikit-learn, or pandas) when someone installs your project.
#
# 2. Local Imports / Reproducibility: It prevents broken import paths (e.g., 
#    "ModuleNotFoundError") across your data pipelines, training scripts, and 
#    deployment modules by letting you run `pip install -e .` (editable mode).
#
# 3. Distribution: It packages your custom ML models, preprocessing pipelines, 
#    or utility helpers so they can be easily shared or deployed to production.
#
# Note: Modern Python tooling is shifting toward using `pyproject.toml`, but 
# you will still see `setup.py` widely used in legacy and active ML codebases.

from setuptools import find_packages, setup
from typing import List

HYPHEN_E_DOT ='-e .'
def get_requirements(file_path: str) -> List[str]:
    requirements = []
    with open(file_path) as file_obj:
        requirements=file_obj.readlines()
        [req.replace("\n","") for req in requirements]
        if HYPHEN_E_DOT in requirements:
            requirements.remove(HYPHEN_E_DOT)
        return requirements
setup(
    name = 'ml clouds project',
    version = '0.0.1',
    author= 'MichauJ',
    author_email= 'janiszewski.mth@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)