person = {"name ":"alcie","age":25,"grade":"A"}

print(person)

person["address"] = "123 main steeet"

person["age"] = 55

if "grade" in person:
    del person["grade"]

print (person)
