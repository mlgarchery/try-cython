# Cython Pure Python Syntax + .pxd Example

This example uses pure Python syntax in `.pyx` and a `.pxd` file to declare C functions.

## Build

We name the python module with a different namen to make sure the cython module is called and not the original python file:

```bash
python setup.py build_ext --inplace
```

## Run

```bash
python test.py
```
