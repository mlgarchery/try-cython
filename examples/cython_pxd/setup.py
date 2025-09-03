from setuptools import setup, Extension
from Cython.Build import cythonize

ext = Extension(
    name="pxd_example",
    sources=["pxd_example.pyx", "pxd_example.c"],
)

setup(ext_modules=cythonize([ext]))
