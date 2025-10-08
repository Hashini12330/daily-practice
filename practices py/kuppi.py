# name = int(input("what is your name? : "))
# print(name*10)

# height=float(input("enter your height: "))
# print(height)

# name = str(input("Enter your name: "))
# print(f"hello {name}")

# val = 6
# print(int(val / 2))            #without int print 3.0 like this

# val = 55
# print( val % 10)


# # 1
# f = 4+6+(2*2)**2
# print(f)

# # 2 
# f = 1 + 3 ** 2 // 5 + 7         #9
# print(f)

# # 3
# f = 7+14%(2**2)+5
# print(f)

# # 4
# f = 11%2+1*2**4+(17+3)
# print(f)

# # 5
# f = 2*3+2**3//3%2
# print(f)

# # 6
# f = 6+9//5%3**3+(5-6)
# print(f)

# # 7
# f =  (1+5)*2**3//5%2
# print(f)

# # 8
# f =  (2+1)*2**3//3+5%2
# print(f)

# #20
# f = 10 *3 // 20 %  4 * 4 / 2 + (10-5+(5*3))
# print(f)

# #19
# f = ((12-2)/5+3)**0+(6+1*5)
# print(f)










############################################### input 50
# sub1 = int(input("enter sub1: "))
# sub2 = int(input("enter sub2: "))
# sub3 = int(input("enter sub3: "))
# sum = sub1 + sub2 + sub3
# avg = sum/3
# print(f"avarage: {avg}")


# sub1 = int(input("enter sub1: "))
# sub2 = int(input("enter sub2: "))
# sub3 = int(input("enter sub3: "))
# sum = sub1 + sub2 + sub3 / 3

# # sum = (sub1 + sub2 + sub3) / 3  
# print(f"avarage: {sum}")    # 116.66666 (priority of precedences) use above this
###################################################



# usd = float(input("enter dollars: "))
# lkr = 290.75

# print(usd*lkr)

# width = float(input("enter width: "))
# height = float(input("enter height: "))

# area = width * height
# print(area)


# base = float(input("length of the base: "))
# h = float(input("enter height: "))

# area= 0.5 * base * h 
# print(area)



# r = float(input("enter the radius: "))
# pi = 22/7
# area= pi*r**2

# print(area)



# km = int(input("enter km: "))
# price = km * 20

# print(price)


# # 1
# a = (input("enter welcome msg:"))

# print(f"Hello, {a}")

# # 2
# name = (input("enter your name : "))
# age = int(input("enter your age: "))
# height = float(input("enter your height: "))



# print(f"My name is {name}")
# print(f"I am {age} yeas old")
# print(f"my height is {height}cm")


# # 04
# b = (input("enter any para: "))
# print(len(b))


# square = int(input("enter length of side: "))
# square_root = square * square
# perimeter = square*4

# print(f"area of the square: {square_root}")
# print(f"perimeter of the square: {perimeter}")


# #15
# price = float(input("Enter the price of the computer: "))
# print("Note: \n      The maximum time allowed for completion is approximately 12 months.\n")

# months=int(input("Enter the number of month: "))

# installment = price / months
# print("you need to pay", installment, "rupees per month for", months,"months")


# # 16

# price=float(input("enter price of the item: "))
# months=int(input("number of months: "))

# interest_permonth=(2/100)*price
# total_interest=interest_permonth*months
# monthly_installment=(price/months)+interest_permonth
# total_amount=price+total_interest

# print("Interest amount per month--> ",interest_permonth)
# print("total interest amount--> ",total_interest)
# print(f"total  amount to be paid for per month--> {monthly_installment:.1f}")
# print("total amount to be paid--> ",total_amount)



# # 17

# price=float(input("enter the price of the item: "))
# vat=price*20/100
# print("VAT(20% Rs:)",vat)



# # 19
# price=float(input("enter the price of the item: "))
# vat_rate=float(input("enter the vat rate %: "))
# ct_rate=float(input("enter CT rate %: "))

# amount_v_r=price* (vat_rate/100)
# amount_c_r=price* (ct_rate/100)

# total_vat_ct= price + (amount_v_r+amount_c_r)

# print("the total amount to be paid: ",total_vat_ct)



# # 20

# total_salary=float(input("Enter your salary: "))
# tax_f= total_salary*2/100
# tax_h= total_salary*3/100
# tax_t= total_salary*1/100
# tax_e= total_salary*2/100

# total_t_a= tax_f+tax_h+tax_t+tax_e

# print("total salary--> ",total_salary)
# print("tax for f--> ",tax_f)
# print("tax for h--> ",tax_h)
# print("tax for t--> ",tax_t)
# print("tax for e--> ",tax_e)
# print("total tax amount--> ",total_t_a)
# print("salary after tax deduction--> ",total_salary-total_t_a)


# # true or false
# print(5 == 5)
# print(8 != 3)
# print(10 > 20)
# print(7 < 15)
# print(12 >= 12)

# print("apple" == "Apple")

# print(2+3 == 5)


# logical operators
# print(1 and 1)  # 1
# print(1 and 0)  # 0
# print(5 == 5 and 5 == 4)    # false

# print(1 or 1)
# print(1 or 0)
# print(5 == 5 or 5 == 8)     #true


# print(5 > 3 and 10 < 20)
# print(8 == 8 or 4 > 10)
# print(not(7 <= 7))
# print(6 != 3 and 2 > 1)
# print(9 < 6 or 3 == 3)

# print(not(10 == 5))
# print(4 >= 4 and 3 < 8)
# print(7 > 3 or 2 > 10)
# print(not(5 > 2 and 3 < 8))
# print(2 + 3 == 5) and (10 != 5 or 7 <= 7)


# print(not(1))   #false
# print(not(0))   #true


################################################################ day 03

# x =10
# if x > 15:
#     print("High")
# else:
#     print("Low")


# num =int(input("enter any number: "))

# if num > 0:
#     print("positive")
# elif num > 0:
#     print("good")    
# else:
#     print("negative")


# x = 3
# if x > 5:
#     print("Big")
# else:
#     print("Saman")

# x = 10
# if x == 10:
#     print("equal")

# x = 7
# if x % 2 == 0:
#     print("even")
# else:
#     print("Odd")

# x = 9

# if x >= 10:
#     print("good")
# elif x > 0:
#     print("Positive")
# else:
#     print("negative")


# a = 5
# b = 5
# if a + b > 9:
#     print("Big sum")


# x = 12
# if x < 10:
#     print("Small")
# elif x== 10:
#     print("Equal")
# else:
#     print("Large")

######################################################## 
# x = 0
# if x:
#     print("True value")
# else:
#     print("False value")
########################################################

# name = "ICT"
# if name == "ict":
#     print("Match")
# else:
#     print("no match")

# x = 6
# if x > 10:
#     print("Greater than 10")
# else:
#     if x >5:
#         print("Greater than 5")
#     else:
#         print("5 or less")

##### or
# y = 6
# if y >= 0:
#     if y == 0:
#         print("number is 0")
#     else:
#         print("number is positive")
# else:
#     print("number is negative")



# angle1 = int(input("enter angle 1 of triangle"))
# angle2 = int(input("enter angle 2 of triangle"))
# angle3 = int(input("enter angle 3 of triangle"))
# sum = angle1 +angle2 + angle3

# if angle1 > 0 and angle2 > 0 and sum == 180:
#     print("yes")
# else:
#     print("no")


# unit = int(input("Enter units: "))

# if unit <= 50:
#     amt = unit * 0.5
#     #print(amt)
# elif unit <= 150:
#     amt = 25 + ((unit - 50 )* 0.75)
#     #print(amt)
# elif unit <= 250:
#     amt = 100 +((unit - 150) * 1.20)
#     #print(amt)
# else:
#     amt = 220 + ((unit -250) * 1.50)

# sur_charge = amt * 0.20
# total_bill = amt + sur_charge
# print(total_bill)

    