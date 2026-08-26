import json

# json_str = '{"name": "Ranjeet", "isTeacher": true}'  # convert true to True, null to None

# # print(type(json_str)) 

# py_obj = json.loads(json_str)

# print(py_obj)

py_obj = {
    "name": "Ranjeet",
    "isTeacher": True
}

json_str = json.dumps(py_obj)

print(type(json_str), json_str)

