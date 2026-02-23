def work_unit(x):
    try:
        return x + 1
    except (TypeError, ValueError):
        return None
