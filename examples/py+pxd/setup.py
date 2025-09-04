from setuptools import setup, Extension
from Cython.Build import cythonize

ext = Extension(
    name="my_extension",
    sources=["pxd_example.py"],
)

setup(ext_modules=cythonize([ext]))
