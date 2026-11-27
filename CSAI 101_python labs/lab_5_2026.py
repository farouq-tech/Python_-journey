#Name : Farouk Arabi Farouk . 
#ID:202511182
#______________________________


#Q_2:
# (b):
# m = 0
# while m <3 :

#     i = m * 5
#     m +=1 
#     print(i ,"\n", m)

#Q_3 :
# i = 0
# while i<10:
#     print(i)
#     i = 10
#     print(i)




# for i in range(10):
#     print(i)
#     i = 10
#     print(i)

# _______________________
#Q_4 :
# x = 7 
# while  x < 16 :
#     print (x)
#     x += 2 
# ______________________________


#Q_5 :
# b=0 ; c=0; d=0; a=0
# for i in range(1,4):
#     x = 0
#     b = b + 1
#     for j in range(1,3):
#         c=c+1
#         x=x+1
#     d = d + 1
# a=a+1

#_______________________________


#Q_6:
# x= 1 
# while x ==1 :
#     print("INFANT")

#____________________________
#Q_7 :

#1:
# c=0 
# while c<10 :
#     c += 1
#     print(c)
#2:
# a=0
# while a<10:
#     a=a+1
#     print(a)
#3:
# b=0
# while b<10:
#     b=b+2
#     print(b)


#__________________________________________

#Q_8 :

# n = int(input("Enter an integer :"))
# loop = True
# counter = 1 
# sum_loops = n 
# while loop :
#     again=input("Do you wish to continue? <Y/N>:").upper( )
#     if again =="N" :
#         break 
#     else :
#         n = int(input("Enter an integer :"))
#         counter +=1
#         sum_loops +=n  
# Avg = sum_loops / counter 
# print ("The average of these numbers is",Avg)



#__________________________________________________________
#Q_9 :
# x = 1 
# sum = 0 

# while sum >= 10000 :
   
#     sum += x**2  
#     x +=1
# print (sum)
#________________________________________________

#Q_10:
# n = int(input("Enter a number: "))

# result = 1
# counter = 1
# exceeded = False

# while counter <= n:
#     result = result * counter
#     if result > 1000000:
#         print("factorial exceeds the limit")
#         exceeded = True
#         break
#     counter = counter + 1

# if not exceeded:
#     print("Factorial of", n, "is", result)

#___________________________________________________________

#Q_11 :

# a = input("Enter the first array  :").split()
# b = input("Enter the second array  :").split()

# if len(a)==len(b) :
#     for i in range (len(a)):
#             sub = int(a[i]) - int(b[i])
#             print ("THe subtraction is:%d" %sub)
# else:
#         print ("the arrays do not match ")


#____________________________________________________
#Q12:
# a = input ("Enter an array :").split()
# b = input ("Enter an array :").split()

# unique = True


# for x in a :
   
#     if x in b :
#         unique = False 

# if unique :
#     print ("unique values")
# else :
#     print ("duplicates exist")
#________________________________________________________
# Q_13 :

# a = input ("Enter the first array :").split()
# b = input ("Enter the scend array :").split()

# result = []

# for x in a:
#     count = 0
#     for y in b:
#         if x == y:
#             count += 1
#     result.append(count)
# print(result) 

#


#Q_14:
# pass_w = input("Enter you pass word :")

# has_lower = False
# has_upper = False
# has_digit  = False
# has_special  = False

# for x in pass_w :
#     if x.islower() :
#         has_lower=True 
    
#     elif x.isdigit():
#         has_upper = True 
        
#     elif x.isupper():
#         has_digit = True 
    
#     elif x in "#$@":
#         has_special = True 


# if has_special and has_lower and has_digit and has_upper and len(pass_w) >= 6 and len(pass_w) <= 20 :
#     print ("Valid password")
# else :
#     print ("Invalid password")

#_____________________________________


#Q_15 :


