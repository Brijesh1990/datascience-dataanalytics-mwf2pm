# json : stands for javascript object notations
# json get or fetch api 
# json used to create any api 

import json 
employee={
    
    "id":1001,
    "name":"het kumar",
    "age":35,
    "department":"IT",
    "salary":25500,
    "skills":["DA","DS","Machine Leaning","LLM","Agentic Ai"]
}

with open("employee_data.json","w") as file:
    if file.mode=="w":
        # convert any data in json formate used dump()
        res=json.dump(employee, file, indent=4)
        print("json data created successfully")
    
    
    print(employee["name"])
    print(employee["skills"])
    