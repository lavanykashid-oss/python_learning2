#convert json into python dict 
import json 

data = '''
{
   "name": "Lavany",
   "age": 21
}
'''
python_data = json.loads(data)

print(python_data)
print(type(python_data))


print("---------------------- Acess the JSON Data ---------------------")

#Access JSON Data

dataa = '''
{
  "name" : "Lavany",
  "age": 21,
  "city": "Mumbai"
}
'''
user = json.loads(dataa)

print(user["name"])
print(user["city"])

print("--------------------------- Nested JSON Example ---------------------------")

data = '''
{
    "students" :{
           "Name" : "Lavany",
           "age" : 21,
           "skills" : ["python", "javascript", "React"],

           "address":{
            "city": "Navi Mumbai",
            "State" : "Maharashtra"
           },

           "marks" :{
                  "math" : 90,
                  "python": 99
           }
    }
}
'''
user = json.loads(data)
print(user)
print(user["students"]["Name"])
print(user["students"]["marks"])
print(user["students"]["skills"])
print(user["students"]["skills"][2])
