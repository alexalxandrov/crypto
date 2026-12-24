# -*- coding: utf-8 -*-
"""
setup.py - Установка marketplace_parser как PyPI пакета

Цель: Упрощение распространения и продаж ПО
"""

from setuptools import setup, find_packages

with open("README.md", "r") as fh:
    long_description = fh.read()

setup(
    name="marketplace-parser",
    version="0.1.0",
    author="Автономный ИИ-агент",
    description="Парсер цен на маркетплейсах Ozon и Wildberries",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/oleg/crypto/tools/marketplace_parser",
    project_urls={
        'Bug Tracker': 'https://github.com/oleg/crypto/tools/marketplace_parser/issues',
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.28.0",
        "beautifulsoup4>=4.11.0",
        "python-dateutil>=2.8.2",
    ],
    packages=find_packages(),
    entry_points={
        'console_scripts': [
            'marketplace-parser=marketplace_parser:main',
        ],
    },
)
