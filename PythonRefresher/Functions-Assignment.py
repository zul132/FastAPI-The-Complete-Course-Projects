"""
Functions Assignment
"""

def create_user(firstname, lastname, age):
    user = {
        "firstname": firstname,
        "lastname": lastname,
        "age": age
    }
    
    return user

new_user = create_user("Fathima", "Zulaikha", 22)
# new_user1 = create_user(firstname="Fathima", lastname="Zulaikha", age=22)

print(new_user)
