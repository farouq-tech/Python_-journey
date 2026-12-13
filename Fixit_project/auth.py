import os

def load_users():           #This function recalls the data From the users file And organize it in dictionary .
    users = []
    
    folder = os.path.dirname(os.path.abspath(__file__))
    file = open(os.path.join(folder, "users.txt"), "r")
    
    for line in file:
        username, password, role = line.strip().split(",")

        user = {
            "username": username,
            "password": password,
            "role": role
        }

        users.append(user)

    file.close()
    return users



def verify_credentials(username, password):          # checking the validation 
    for i in load_users():
        if i["username"] == username and i["password"] == password:
            return i

    return None





def login() :
 
    print("Welcome to FixIt !")

    user_name = input ("User Name:")
    password =input("Password :")

    user_login =verify_credentials(user_name, password)

    
    if user_login is not None :
        print ("Login Successful")
        return user_login 
    else :
        print("Login Failed ")
        return None
    




        


    