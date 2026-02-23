# Base processor without type annotations

def process_data(data):
    result = {}
    for k, v in data.items():
        result[k] = v * 2
    return result
