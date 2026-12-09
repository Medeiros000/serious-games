from setuptools import find_packages, setup

setup(
    name='XAPI Serious Game Random Data Generator',
    version='1.0.0',
    description='Random Data Generator following the Experience API for Serious Games Profile (xAPI-SG)',
    author='eUCM Group, Julio SANTILARIO BERTHILLIER',
    author_email='',
    python_requires='>=3.10',
    packages=find_packages(),
    install_requires=[
        'ipywidgets',
        'ipython',
    ],
)
