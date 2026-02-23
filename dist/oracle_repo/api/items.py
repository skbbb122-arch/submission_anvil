def list_items(page: int = 1, page_size: int = 10):
    # return static list and support pagination
    items = [{"id": i, "name": f"item{i}"} for i in range(1, 51)]
    if page < 1:
        page = 1
    start = (page - 1) * page_size
    end = start + page_size
    return items[start:end]
