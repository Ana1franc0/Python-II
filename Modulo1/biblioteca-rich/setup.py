from setuptools import setup, find_packages

setup(
    name="personalizador-rich",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        'rich>=13.0.0',
    ],
    author="Seu Nome",
    description="Pacote para formatação de texto com Rich",
    python_requires=">=3.7",
)