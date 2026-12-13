from auth import login
from user_menu import user_menu

def main():
   
    user = login()
    if user is not None:
        if user["role"] == "admin" :   # المفروض هتا نظهر الاوبشنز بتاعت الادمن 
            print("Welcome Admin")
        elif user["role"] == "user" :   #هنا بنظهر الاوبشنز بتاعت اليوسر العادي  
            user_menu()


if __name__ == "__main__": 
    main()            



