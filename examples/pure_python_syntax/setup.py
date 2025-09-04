from setuptools import setup, Extension
from Cython.Build import cythonize

ext = Extension(name="primeslib", sources=["primes.py"])

setup(ext_modules=cythonize([ext]))
