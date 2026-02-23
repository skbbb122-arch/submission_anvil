from functools import lru_cache


@lru_cache(maxsize=256)
def process_heavy(x):
    # expensive computation placeholder
    return x * x
