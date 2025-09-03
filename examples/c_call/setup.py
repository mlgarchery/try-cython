from setuptools import setup, Extension
from Cython.Build import cythonize

ext = Extension(
    name="call_c",
    sources=["call_c.pyx", "cfunc.c"],
)

setup(ext_modules=cythonize([ext]))
