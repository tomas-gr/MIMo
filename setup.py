from setuptools import setup

import re

# pkg_resources was removed from setuptools>=81; parse requirements.txt directly.
# Pins are dropped so MIMo can live in a shared environment: requirements.txt keeps
# the exact upstream versions, and the host project pins what it needs (mujoco 4.x
# is NOT compatible with this code; use mujoco==3.3.0).
with open('requirements.txt') as requirements_txt:
    install_requires = [
        re.split(r'[=<>!~]', line.strip(), maxsplit=1)[0]
        for line in requirements_txt
        if line.strip() and not line.startswith('#')
    ]

setup(
    name='MIMo',
    version='2.0.0',
    url='',
    license='',
    author='Francisco M. López, Dominik Mattern, Miles Lenz, Pierre Schumacher',
    packages=['mimoEnv', 'mimoVision', 'mimoVestibular', 'mimoProprioception', 'mimoTouch', 'mimoActuation', 'mimoGrowth'],
    install_requires=install_requires,
    author_email='lopez@fias.uni-frankfurt.de',
    description='MIMo-v2 library'
)