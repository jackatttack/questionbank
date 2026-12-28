"""SymPy, loaded the first time it is used and not before.

Role: clean · Part of: questionbank · Pure

    from .lazy_sympy import sp

SymPy is slow to load, and only the curved perimeter questions need it. Import
it this way and every other ladder, and the app itself, starts without it.
"""


class LazySymPy:
    def __getattr__(self, name):
        import sympy
        return getattr(sympy, name)


sp = LazySymPy()
