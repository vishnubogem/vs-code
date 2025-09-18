import json

data = {"name": "Mounik", "role": "DevOps"}
json_str = json.dumps(data)  # dict → JSON
print("JSON:", json_str)

parsed = json.loads(json_str)  # JSON → dict
print("Parsed:", parsed)
