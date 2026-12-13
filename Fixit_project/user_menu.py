def user_menu ():
    
    print("1-Submit a New Complaint\n2-View My Complaints\n3-Track Complaint Status\n4-logout")

    choice =int(input("Enter your order :"))
    if choice == 1 :
        print ("submit a new complaint")
    elif choice == 2 :
        print ("View my complaints")
    elif choice == 3 :
           print ("Track the complaint ")

    elif choice == 4 :
            print ("Logging out")
    else :
         print("Invalid choice")
