## Task 10: Decimal-Aware JSON Serializer

`serializers.dumps` currently uses `json.JSONEncoder` which fails for `Decimal` and `datetime` types. Implement a `CustomJSONEncoder` that handles `decimal.Decimal` and `datetime.datetime`.

Requirements:
1. Add `CustomJSONEncoder` in `serializers.py` and use it in `dumps`.
2. Tests will look for `Decimal` or `datetime` handling in the file.
