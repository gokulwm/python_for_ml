import json

dict1 = {"name": "Gokul M", "age": 19, "Mark": 89}
json_data = json.dumps(dict1, indent=4)
print(json_data)
print(type(json_data))

dict2 = json.loads(json_data)
print(dict2, type(dict2))

