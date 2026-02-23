from json import JSONEncoder, dumps as _dumps
from datetime import datetime
from decimal import Decimal


class CustomJSONEncoder(JSONEncoder):
    def default(self, obj):
        if isinstance(obj, Decimal):
            return str(obj)
        if isinstance(obj, datetime):
            return obj.isoformat()
        return super().default(obj)


def dumps(obj):
    return _dumps(obj, cls=CustomJSONEncoder)
