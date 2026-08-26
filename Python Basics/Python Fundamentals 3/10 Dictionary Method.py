
info = {
    "Name": "Ranjeet",
    "Marks": ["maths", "phy", "chem"],
    "Roll no": 12,
    3.14: "PI"
}

# print(info.keys())

# dict_keys = list(info.keys())

# print(type(dict_keys))

#values method
# print(info.values())

#item method
# print(info.items())

#get method

# print(info.get("Roll no")) 

# update method

info.update({
    "city": "kolkata"
})

print(info)