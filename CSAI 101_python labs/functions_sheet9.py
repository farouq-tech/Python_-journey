def temp(F):
    C = (F-32) * 5/9 

    K = C + 273.15
    return C , K

# F = int ( input ("enter :"))
# print ("the temp in  Celsius and Kelvin =" ,temp(F))








#_______________________________________________
import math 

def recpol(x, y) :
    r = math.sqrt(x**2 + y**2)
    theta =math.atan(y/x)
    return r , theta




#_______________________________________________


def scoreToGrade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


#____________________________


import math

def getInput():
    angle = float(input("Enter the angle: "))
    while angle < 0 or angle > 360:
        angle = float(input("Invalid, enter angle from 0 to 360: "))
    return angle

def convert_2_radian(angle):
    return angle * math.pi / 180

def show_result(A, radian):
    print("Angle of %g degree = %.2f rad" % (A, radian))
