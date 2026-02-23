import threading

_DATA = {}
_LOCK = threading.Lock()


def store(key, value):
    with _LOCK:
        _DATA[key] = value


def retrieve(key):
    with _LOCK:
        return _DATA.get(key)
