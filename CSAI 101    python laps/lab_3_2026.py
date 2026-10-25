#NAME : Farouq Arabi 
#ID : 202511182
#Lab_3:
#-------------------------

# gen_problem :

#Q_1 :
# N =int ( input ("Enter num : "))
# counter = 0 

# for i in range (1,N+1):

#     if i %3 ==0 :
#         counter+=1
#         print (i)
# print ("The num of nums : " ,counter)


#---------------------------------------

#Q_2 :

# price =float( input ( "Enter your price :"))

# items =float (input ("Enter numm of items : "))
# F_bill =price*items

# if F_bill > 500 :
#     F_bill*=0.9
# print ("Your bill = ", F_bill)



#sol_2__Q2 :

# N = int (input ( "Enter num of items : "))
# bill=0
# for i in range (N ):
#     price =float(input ("Enter your price :"))
#     bill += price
#     if bill > 500 :
#         bill*=0.9
# print (bill) 

#_______________________________________________________________________________________________________________________________________________________________________________________
#sheet problems :
#---------------
#Q_3 :
# Name =input ("Enter your fall name :").split()
# print ("Your first name is :",Name[0])
# print ("Your last name is :",Name[-1])


#Q_5 :

# value = int(input('Enter a value:'))
# L =input('Enter list of values:').split()
# counter= 0 

# for item in L:
#     x =int(item)

#     if x <= value : 
#         counter +=1
 

# if counter > 0 :
#     print ("You have ",counter," values are less than your value ")
# else :
#      print ("ALL items are greater")


#Q_6 :



# sal = input ( " Enter salaries : ").split ()
# tax = float(input ( "Enter Taxes :"))
# Sal_After_Tex =[] 

# for i in sal :
#     x = int(i)
#     calc = x - (tax*x) 
#     Sal_After_Tex.append(calc)

# print ("Salaries After Taxes :",Sal_After_Tex)



#Q_7 : 

# x = input ( " Enter a sentenc :")
# counter = 0

# Vowels = ["a","e","o","i","u"]

# for i in x : 
#     if i.lower() in Vowels:  # if i == Vowels[0] or Vowels[1] or Vowels[2] or Vowels[3] or Vowels[4]:       كده الكود دائما true لان انت مكررتش i==Voules[] مع كل indexm ,بايثون بيقرأها كدده : (i == Vowels[0]) or (Vowels[1]) or (Vowels[2]) or ...
#         counter += 1 

# if counter != 0 :
#     print ("The num of vowels = ",counter)

# else :
#     print("No vowels found") 




#Q_8 :

# a = input ( " ENter list of nums :").split()
# b = []

# for i in a :
#     x = int (i)
#     b.append (x**2) 

# print (b)



#Q_9 : 

# S_1 = input ( "Enter S1 :")
# S_2 = input ( "Enter S2 :")
# mismatch = False 
# for i in range (len(S_1)):
#     if  S_1[i] != S_2[i]  :
       
#        print ("Mismach at index :" , i)
#        mismatch = True 

   
# if not mismatch:
#     print("Identical Strings")   













#______________________________________________________________________________________________________________________________
#Q_10 :
#ده الكود الأولي من غير مساعدة  الAI:
#ده اتكتب من غير اي تيست لحد ماخلصت الكود عملت تيست في الاخر و بدأت تظهر المشاكل !



# grades =input ( "Enter grades: ").split ()
# count_0f_invalide =0
# count_of_v =0 
# b =[]
# summition_for_AVG = 0

# for i in grades :
#     x=int(i)
#     if x <= 100 and  x > 0 :
#         b.append(1)
#         count_of_v += 1
#         summition_for_AVG += x         # i here it means add value of index i to summition_for_Avg  ,السؤال بقا ايه اللي الدكتور بقا كان بيقوله على طريقة كتابة اللوب ؟؟!
#     else :
#         count_0f_invalide += 1 
#         b.append(0)

# Avg = summition_for_AVG / count_of_v

# print ("Checking elmentes :",b)

# print("Avarege of grades =",Avg)


# highest =0
# lowest = 0
# greater_than_85 = 0
# num_of_greterthan_Avg= 0 
# for n in grades :
#     w = int(n)
#     if w > highest :
#         highest = w 

#     elif w < lowest :
#         lowest = w 

#     if w > 85 :
#         greater_than_85 +=1

#     if w > Avg :
#         num_of_greterthan_Avg += 1


# print ("The lowest grade is :", lowest)
# print ("The highest grade is :", highest)
# print (" num_of_greter_than_Avgm :", num_of_greterthan_Avg)
# print ("num of grades greater than 85 is :", greater_than_85)



#____________________________________________________________________
# تعديل كلود  و تصحيحه للكود :(

# [ADDED] try/except عشان لو المستخدم كتب حاجة مش رقم يطلب الإدخال تاني
while True:
    try:
        # [CHANGED] التحويل لأرقام بقى مرة واحدة هنا بدل int() في كل لوب
        grades = [int(g) for g in input("Enter grades: ").split()]
        break
    except ValueError:
        print("Invalid input! Please enter numbers only, separated by spaces.")

# [CHANGED] أسماء المتغيرات اتصلحت وبقت snake_case
count_of_invalid = 0
count_of_valid = 0
valid_flags = []          # [CHANGED] كانت b
sum_of_grades = 0         # [CHANGED] كانت summition_for_AVG

# [CHANGED] for i in range(len(grades)) عشان نشتغل بالـ index
for i in range(len(grades)):
    grade = grades[i]                 # [CHANGED] كانت x = int(i)
    if 0 <= grade <= 100:             # [CHANGED] الشرط كان x > 0 فبيرفض الدرجة 0
        print(grade, "-> Valid")      # [ADDED] طباعة Valid لكل درجة (جزء a)
        valid_flags.append(1)
        count_of_valid += 1
        sum_of_grades += grade
    else:
        print(grade, "-> Invalid")    # [ADDED] طباعة Invalid لكل درجة (جزء a)
        valid_flags.append(0)
        count_of_invalid += 1

print("Number of invalid grades:", count_of_invalid)   # [ADDED] طباعة عدد الدرجات الغلط
print("Checking elements:", valid_flags)               # [CHANGED] إملاء elements

# [ADDED] حماية من القسمة على صفر لو مفيش أي درجة صحيحة
if count_of_valid == 0:
    print("No valid grades entered.")
else:
    avg = sum_of_grades / count_of_valid               # [CHANGED] كانت Avg
    print("Average of grades =", avg)                  # [CHANGED] إملاء Average

    # [CHANGED] البداية بـ None بدل 0، عشان lowest ما يفضلش 0 دايماً
    highest = None
    lowest = None
    highest_pos = -1                                   # [ADDED] مكان أعلى درجة
    lowest_pos = -1                                    # [ADDED] مكان أقل درجة
    count_above_85 = 0                                 # [CHANGED] كانت greater_than_85
    count_above_avg = 0                                # [CHANGED] كانت num_of_greterthan_Avg

    for i in range(len(grades)):                       # [CHANGED] range بدل for n in grades
        if valid_flags[i] == 1:                        # [ADDED] تجاهل الدرجات الغلط في كل الحسابات
            grade = grades[i]

            # [CHANGED] if منفصلة بدل if/elif، وبتقارن بـ None الأول
            if highest is None or grade > highest:
                highest = grade
                highest_pos = i                        # [ADDED]
            if lowest is None or grade < lowest:
                lowest = grade
                lowest_pos = i                         # [ADDED]

            if grade > 85:
                print("Student at position", i, "has", grade, "(> 85)")        # [ADDED] عرض الطالب (جزء e)
                count_above_85 += 1

            if grade > avg:
                print("Student at position", i, "has", grade, "(> average)")   # [ADDED] عرض الطالب (جزء f)
                count_above_avg += 1

    # [CHANGED] رسائل الطباعة اتصلحت وبقت واضحة، ومعاها الأماكن
    print("The lowest grade is:", lowest, "at position", lowest_pos)    # [CHANGED] أضفنا المكان
    print("The highest grade is:", highest, "at position", highest_pos) # [CHANGED] أضفنا المكان
    print("Count of grades above average:", count_above_avg)
    print("Count of grades above 85:", count_above_85) 





