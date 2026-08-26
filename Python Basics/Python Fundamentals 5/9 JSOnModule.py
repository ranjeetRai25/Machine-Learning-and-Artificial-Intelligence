

import json


# with open("D:\AI-Ml\Python lectures\Python Fundamentals 5\data.json", "r") as f:
#     py_obj = json.load(f)
#     print(type(py_obj), py_obj)

data = {
    "name": "Ranjeet",
    "age": 26,
    "isTeacher": True
}


with open("D:\AI-Ml\Python lectures\Python Fundamentals 5\data.json","w") as f:
    json.dump(data, f, indent=4, sort_keys= True)

