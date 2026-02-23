# Base cache module without memoization

def process_heavy(x):
    # Expensive computation (not memoized in base)
    return x * x
