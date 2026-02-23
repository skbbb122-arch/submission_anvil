# Base items API without pagination signature

def list_items():
    items = [{"id": i, "name": f"item-{i}"} for i in range(1, 51)]
    return items
