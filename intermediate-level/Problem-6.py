# Problem-6: Flatten a Nested JSON
# Flatten a nested dictionary for storage in tabular format or NoSQL DB.
# Input: {"a": {"b": 1}}
# Output: {"a.b": 1}
# Hint: Use recursion.

def flatten_json(data, parent_key='', sep='.'):
    items = {}
    for k, v in data.items():
        new_key = parent_key + sep + k if parent_key else k
        if isinstance(v, dict):
            items.update(flatten_json(v, new_key, sep=sep))
        else:
            items[new_key] = v
    return items

print(flatten_json({"a": {"b": 1}}))
