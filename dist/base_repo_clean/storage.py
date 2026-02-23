# Base storage without locking (not thread-safe)

_DATA = {}

def store(key, value):
    _DATA[key] = value

def retrieve(key):
    return _DATA.get(key)
