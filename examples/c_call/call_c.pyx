cdef extern from "cfunc.h":
    int add(int, int)

def py_add(int a, int b):
    return add(a, b)
