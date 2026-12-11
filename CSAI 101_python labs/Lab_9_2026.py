#Name : Farouq Arabi Farouq 
#ID: 202511182
#section:18 
#--------------------------



#Q_1 :
# def myfun1():
#     x = input("Enter List x:").split()
#     s=0
#     for i in range(len(x)):
#         s +=int(x[i])
#     return s
# print(myfun1())
#__________________________________---
#Q_2 : 
# 
# 
# Returns : 15 . 
# def foo1(x):
#     a=foo2(x*2)
#     return a
# def foo2(x):
#     y= x+5
#     return y

# x =int(input("Enter x :"))
# print (foo1(x))

#__________________________________
#Q_3 :

#a :

# def Angle_Type(A) :
#     if A==0 :
#         return "zero "
#     elif A<90 :
#         return "acute" 
#     elif A==90 : 
#         return "right"
#     elif A>90 and A<180 :
#         return "obtuse"
#     elif A==180 :
#         return "straight"
#     elif A>180 and A < 360 :
#         return "reflex"
#     else :
#         return "complete"

# angle = float (input("Enter the angle :"))
# print (Angle_Type(angle))

#B :

# def GeneralAngle_Type2(B):
#     if B < 0 :
#         return"Negative"
#     elif 0 <= B <= 360 :
#          return Angle_Type(B)
#     else :
#         return Angle_Type(B% 360 )

# B = float ( input("Enter the angle:"))
# print (GeneralAngle_Type2(B))
    
    
    
#_________________________________________________
# 
# Q_4 :

# from functions_sheet9 import temp 

# F = float(input("Enter the temp :")) 
# C ,K = temp(F)

# print("the conversion to Celsius = ",C)
# print("the conversion to Kelvin = ",K)



#__________________________________________________

#Q_5 :

# from functions_sheet9 import recpol

# x = float(input ( "Enter x :"))
# y = float(input ( "Enter y :"))

# R , theta = recpol(x,y)

# print("r =", R)
# print("Theta=", theta)




##__________________________________________________________
#Q_6 :

# from functions_sheet9 import scoreToGrade

# x = input ("Enter students scores :").split()
# Grade=[]
# for i in x :
#     Grade.append(scoreToGrade(int(i)))
# print(Grade)


#_____________________________________

#Q_7 :
# from functions_sheet9 import getInput, convert_2_radian, show_result

# d = getInput()
# r = convert_2_radian(d)
# show_result(d, r)



#____________________________________


#Q_8 : 

# def reverse_string(s):
#     result = []
#     for i in range(len(s) - 1, -1, -1):
#         result.append(s[i])
#     return "".join(result)

# s = input("Insert your string: ")
# print("The reversed string is:", reverse_string(s))

#__________________________
#Q_9:



