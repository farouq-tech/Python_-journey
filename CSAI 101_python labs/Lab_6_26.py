#sheet 6 :
#Name :Farouq Arabi Farouq 
#ID: 202511182 
#____________________


#Q1 
"""
a) e. Invalid syntax (math is not imported).
Fix:
import math
print('The value of pi=%4.2f' % math.pi)
Output: The value of pi=3.14

b) e. Invalid syntax (missing opening quote before pi and math is not imported).
Fix:
import math
print('pi=22/7=%4.3f' % math.pi)
Output: pi=22/7=3.142

c) Invalid syntax (two statements on the same line without separator and two format placeholders with only one variable).
Fix:
x = 20 / 5
print('20/5=%d=%4.2f' % (x, x))
Output: 20/5=4=4.00
"""

#Q2 :
"""
Output:
3.863	3.86	3.9
4	3

Difference: %.0f rounds the float to the nearest integer (4), while %d truncates the decimal part (3).
"""

#Q3 
# print('My name is Ahmed\nFriends call me "Mido :)"\nI don\'t like apples\\bananas\\peaches')



#Q4 
"""
Hello. My name is ahmed. I am from Cairo
['Hello.', 'My', 'name', 'is', 'ahmed.', 'I', 'am', 'from', 'Cairo']
['Hello. My name is ahmed. I am from Cairo']
['Hello', ' My name is ahmed', ' I am from Cairo']
['Hello', 'My name is ahmed', 'I am from Cairo']
"""


#Q_5 :
# x = input("Enter any thing : ").split()
# for i in x :
#     print (i)

#___________________
#Q_6 :

# x = input ("Enter a sentence :")
# r = x.replace(" " , "-")
# print(r)

#___________________________
#Q_7 :

# x = input ("Enter :").split()

# revers_x= x[::-1]
# result = " ".join(revers_x)
# print (result)

#_______________________________
#Q_8 :


# file = open("D:\VS projects\CSAI 101_python labs\ farouq","w")
# file.write("Hello, My name is Farouq \n")
# file.write("This is the first time with learning how to write in file by using python ")



#________________________
#Q9:


infile = open("covid19.txt", "r")
lines = infile.readlines()
infile.close()

names = []
ratios = []
total_infected = 0

for line in lines:
    parts = line.split()
    if len(parts) < 5:
        continue

    name = parts[0]
    total_cases = int(parts[1].replace(",", ""))
    active_cases = int(parts[2].replace(",", ""))
    total_death = int(parts[3].replace(",", ""))

    ratio = total_death / (total_cases - active_cases) * 100

    names.append(name)
    ratios.append(ratio)
    total_infected += total_cases

average = total_infected / len(names)

max_index = ratios.index(max(ratios))
min_index = ratios.index(min(ratios))

outfile = open("covidStats.txt", "w")

for i in range(len(names)):
    outfile.write(f"{names[i]:<10} {ratios[i]:.2f}%\n")

outfile.write(f"\nTotal = {total_infected} and avg = {average:.3f}\n")
outfile.write("Death Ratio:\n")
outfile.write(f"Max==>{names[max_index]}({ratios[max_index]:.2f}%) and "
              f"Min==>{names[min_index]}({ratios[min_index]:.2f}%)\n")

outfile.close()