# Base worker with a bare except (buggy)

def work_unit(x):
    try:
        return x + 1
    except:
        # bare except in base
        return None
