student=[
    {"name": "Afzaal","department": "HR","salary": 2000},
    {"name": "Ahmad","department": "finance","salary": 32443},
    {"name": "Afzaals","department": "HR","salary": 20088},
]

for name in student:
    name = name['name']
    if name =="Afzaal":
        print("Name found")
    else:
        print("Not found")
   