from typing import Dict


def process_data(data: Dict[str, int]) -> Dict[str, int]:
    # preserve behavior while adding explicit type annotations
    result: Dict[str, int] = {k: v for k, v in data.items()}
    return result
