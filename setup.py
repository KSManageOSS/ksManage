#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""Setup for ksmanage_sdk."""

import ast
import io
import setuptools
from setuptools import setup

INSTALL_REQUIRES = (
    ['pycryptodome >= 3.5.0', 'PyYAML', 'requests >= 2.9.1', 'Jpype1', 'requests-toolbelt']
)


def version():
    """Return version string."""
    with io.open('ksmanage.py') as input_file:
        for line in input_file:
            if line.startswith('__version__'):
                return ast.parse(line).body[0].value.s


with io.open('README.md') as readme:
    setup(
        name='ksmanage',
        version=version(),
        description='kaytus server manager api',
        long_description=readme.read(),
        license='GPL-3.0-or-later',
        author='ksmanage',
        author_email='ksmanage.oss@kaytus.com',
        url='https://github.com/KSManageOSS/ksManage',
        classifiers=[
            'Programming Language :: Python',
            'Programming Language :: Python :: 3',
            'Programming Language :: Python :: 3.4',
            'Programming Language :: Python :: 3.5',
            'Programming Language :: Python :: 3.6',
            'Programming Language :: Python :: 3.7',
            'Programming Language :: Python :: 3.8',
        ],
		install_requires=INSTALL_REQUIRES,
        py_modules=['ksmanage'],
		packages=setuptools.find_packages(),
		include_package_data=True
    )
