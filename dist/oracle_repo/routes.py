ROUTES = [
    ("/", "index_handler"),
    ("/profile", "get_profile"),
]

def register_routes(app):
    for path, handler in ROUTES:
        app.add_route(path, handler)
