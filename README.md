I explore different ways to build a python module with Cython:
- with a C lib
- Cython syntax (.pyx file)
- pure python syntax with cython types annotations (one .py file). A little benchmark comparing the direct python execution with the execution after compiling with Cython shows a 94% reduction in processing time.
- python syntax with .pxd file
