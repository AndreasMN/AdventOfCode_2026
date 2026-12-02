import functools
import time
from typing import Callable, ParamSpec, TypeVar

P = ParamSpec("P")  
R = TypeVar("R")    


def log_execution(func: Callable[P, R]) -> Callable[P, R]:
    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"    - {func.__name__}: {elapsed:.6f}s and returned: {result!r}")
        return result
    return wrapper