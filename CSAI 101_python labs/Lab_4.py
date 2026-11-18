#Name : Farouk Arabi 
#ID : 202511182
#_______________________________________________

#Q_1:


#Part_1:
# x = 5
# y = -10
# if x > 0 :
#     if y > 0 :
#         print('first option')
#     else :
#         print("second option")

# else:
#     if y > 0 :
#         print('third option')
#     else:
#         print('fourth option')

#Part_2:


#___________________________________
#Q_5 :

# for i in range (5):
#     weight = int(input("Enter your Weight :"))
#     unit = int ( input("Enter your weight's unit /'1:MG, 2:KG, 3:Ton/' :"))

#     if weight < 0 and unit == 1 or  2 or  3 :

#         if unit == 1 :
#             weight_in_grams = weight / 10**3 
#         elif unit == 2 :
#             weight_in_grams = weight * 10**3  # KG 
#         else :
#             weight_in_grams = weight * 10**6 # ton 

#         print ("Your wight in grams =",weight_in_grams )

#     else :
#         print ("You wrote  invalid weight or invalid unit , Pleas check your entries ! ")

#     answer =input("Do you want to make anther conversion? ").lower()
#     if answer != "yes":
#         print("Good Bye !")
#         break
#__________________________________________________________________________________________

#Q_6 :

# print ("Menu :\nsoup section :vegetables(v), seafood, mushroom(v).\nMeals section : burger, grilled chicken, mashed potatoes(v).")

# soup = input ("Pleas peck up your soup :").lower().strip()
# meal = input ( "Pleas peck up your meal :").lower().strip()

# soup_v= soup == "vegetables" or soup == "mushroom" 
# meal_v= meal == "mashed potatoes"


# if soup_v and meal_v :
#     print ("You love vegetables ")

# elif not soup_v and not meal_v :
#     print ("You hate vegetables")

# else :
#     print ("You neither hate nor love vegetables")

#_____________________________________________________________________

#Q_7: 

# print("Find x in this equation :\' ax**2 + bx + c = 0 \', Enter the given coefficients ")

# a= int (input ("Enter the coefficient a : "))
# b= int (input ("Enter the coefficient b : "))
# c= int (input ("Enter the coefficient c : "))

# if a == b and b ==c and c == 0 :
#     print ("x belongs to Real numbers And it could be any real num ")

# elif a ==b and b ==0  and not c ==0  :
#     print ("you have contradiction in this equation ! , it means the eq has no solution  ")

# elif a==0 and not b ==0 and not c == 0:
#     x = -c / b 
#     print ("It's a linear equation now so x = -c/b =",x)

# else :  #x1,2 = 
#     D = b**2 - 4*a*c                          # the part under the root

#     if D > 0:
#         x1 = (-b - D**0.5) / (2*a)
#         x2 = (-b + D**0.5) / (2*a)
#         print("x1 = %.2f , x2 = %.2f" % (x1, x2))
#     elif D == 0:
#         x = -b / (2*a)
#         print("One repeated root: x = %.2f" % x)
#     else:
#         print("No real solution because D is negative")

#____________________________________________________________________

#Q_7 :

# friends =input("Enter the friends : ").lower().split(",")
# presents = input ("Enter presents :").lower().split(",")
# present =[p.strip() for p in presents]
# ahmmed_wishs = input ("Enter what is the wish ??").lower()

# found = False
# for i in range (len(presents)):
#     if presents[i]==ahmmed_wishs :
#         found= True
#         print("Oh %s thank you " %(friends[i]))

# if not found :

#         print ("oop ,sorry non ")


#_________________________________________________________




