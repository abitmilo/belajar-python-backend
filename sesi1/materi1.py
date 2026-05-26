user_database = []

def add_user(name, age, job):
    new_user = {
        "name":name,
        "age" : age,
        "job" : job
    }
    
    user_database.append(new_user)
    print(f"Success! User'{name}' has been added." )
    
add_user("Abit", 24, "Software Engineer")
add_user("Budi", 24, "Backend Engineer")
add_user("Siti", 24, "IT Consultan")

print(f"\nCurrent Database State: ")

for user in user_database:
    print(f"Name : {user["name"]} | Age : {user["age"]} | Job : {user["job"]}")