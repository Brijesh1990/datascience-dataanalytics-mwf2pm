import json
import os 
# create a file 
FILE="students.json"
# load data 
def load_data():
    if os.path.exists(FILE):
        with open(FILE,"r") as f:
            return json.load(f) 
    return []

# save data 
def save_data(data):
    with open(FILE,"w") as f:
        json.dump(data, f, indent=4)
        
# add students
def add_students():
    students=load_data()
    sid=input("Enter students ID :")
    if any(s["id"]==sid for s in students):
        print("students id are already exist")
        return 
    name=input("Enter your Name :")
    age=input("Enter your Age :")
    course=input("Enter your course :")
        
    students.append(
            {
                "id":sid,
                "name":name,
                "age":age,
                "course":course
            }
        )
        
    save_data(students)
    print("students added successfully")
                
# display students 
def display_students():
    students=load_data()
    for s in students:
        print(s)
        
# search students 
def search_students():
    students=load_data()
    sid=input("Enter students ID for Search Students :")
    for s in students:
        if s["id"]==sid:
            print(s)
            return 
    print("students id does not avaialble try again")    
    
# create a function for delete students
# def delete_students():
#     students=load_data()
#     sid=input("Enter students ID for Delete Data :")
#     updated=[s for s in students if s["id"]!=sid]
#     if len(updated)==len(students):
#         print("students id does not available")
#     else:
#         save_data(updated)
#         print("students data successfully deleted")

def delete_students():
    students=load_data()
    sid=input("Enter students ID for Delete Data :")
    for s in students:
        if s["id"]==sid:
            students.remove(s)
            print("data successfuly deleted")
            save_data(students)
            
            return 
    print("Id does not found")
    
# choce based prformed action 
while True:
    print("================================")
    print("    students managements systems")
    print("================================")
    print("1. Add Student")
    print("2. Display Student")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. exit")
    choice=int(input("Enter your choice : "))
    
    if choice==1:
        add_students()
    elif choice==2:
        display_students()
    elif choice==3:
        search_students()
    elif choice==4:
        delete_students()
    elif choice==5:
            print("application closed thanks for used")
            break 