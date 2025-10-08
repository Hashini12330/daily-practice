# import math
# def find_math ():
#     return math.pi 
# print(find_math())

# #find square root

# def find_square_root(n):
#     return math.sqrt(n)
# print(find_square_root(16))

# #find power

# def find_pow(a,b):
#     return math.pow(a,b)
# print(find_pow(2,3))

# #find floor & ceil

# def find_floor(x):
#     return math.floor(x)
# print(find_floor(6.86))

# def find_ceil(x):
#     return math.ceil(x)
# print(find_ceil(6.86))


# # with lambda

# find_root = lambda n : math.sqrt(n)
# print(find_root(16))

# #lambda too short

# print((lambda x: math.floor(x))(5.6))

# #ascending ordr
# def is_in_oreder(s):
#     return list(s) == sorted(s)
# print(is_in_oreder("acb"))

# # when math not found return science
# def get_math_score(dic):
#     return dic.get('math','science')
# print(get_math_score({"science" : 56}))

# #
# def get_math_score(dic):
#     if 'math' in dic:
#         return dic['math']
#     elif 'science' in dic:
#         return dic['science']
#     else:
#         return 'not found'
# print(get_math_score({'science':80}))

# # 1 - Using operators with list
# x = object()
# y = object()

# x_list = [x] * 10
# y_list = [y] * 10
# big_list = x_list + y_list

# print("x_list contains %d objects" % len(x_list))
# print("y_list contains %d objects" % len(y_list))
# print("big_list contains %d objects" % len(big_list))

#     # testing code
# if x_list.count(x) == 10 and y_list.count(y) == 10:
#     print("Almost there...")
# if big_list.count(x) == 10 and big_list.count(y) == 10:
#     print("Great!...")

# # 2 - using list & modifies
# word = ["hello"]
# upper_case = ''.join([words.upper() for words in word]) + 'W'
# print(upper_case)


# # "h" to "H"
# word = ["hello"]

# upper_case =  word[0][0].upper() + word[0][1:]
# print(upper_case)

# # other type of capitalize
# words = ["hello"]
# upper_case = words[0].capitalize()
# print(upper_case)


# # replace element
# a = ["Hello"]
# change = a[0].replace("o","w") 
# print(change)






# # 3 - List add new int
# x = [1,2,3,5,6]
# y = [a for a in x if a % 2 == 0]
# y.append(8)
# print(y)

# # 4 - Tuple change(But tuple don't change)
# a = (1,2,2,3)
# b = a + (5,)
# print(b)

# # string formatting
# data = ("John", "Doe", 53.44)
# format_string = "Hello %s %s. Your current balance is %.2f."

# print(format_string % data)

# # String operators
# astring = 'hello world'
# print(astring[2:9:4])
# print(astring.count("o"))
# print(astring.index("w"))
# print(astring[2:9])
# print(len(astring))
# print(astring[1::2])
#    # REVERSE A STRING
# string = "hello world!"
# print(string[::])

# # Check end & start with respectively(output as boolean)
# string = "hello world!"
# print(string.startswith("hello"))
# print(string.endswith("world"))

# # stars together
# for i in range (1,6):
#     space = "  " * (6 - i) * 1
#     star = "*   " * i
#     stars = "   *" * (6 - i ) * 1
#     print(space + star + stars)

#  ###   
# # upper star
# for i in range (1,6):
#     space = "  " * (6 - i) * 1
#     star = "*   " * i
#     print(' ' , space + star)

# # lower star
# for j in range (6 ,0 , -1): # "start, stop, step"  -->"0" mean: stops before reaching 0  
#     spaces = "  " * (6 - j) * 1
#     stars = "  * " * j
#     print(spaces + stars)
#  ###


# ## use bytes, bytearray & memoryview
# data = b"Python"  # immtable
# mv = memoryview(data)

# print(mv.tobytes())
# print(mv)  # memory location view
# data = bytearray(b"Python") #convert it mutable
# mv = memoryview(data)

# mv [0] = 97
# print(data)
# print(mv.tobytes()) # It change original data

# # for loop with characters
# txt = 'The best things in life are free!'
# if 'free '  in txt:
#   print('Yes, free is present in the text.')


# # repr() &.strip() usage
# txt = " Hello world hi "
# print(repr(txt.strip()))
# print(repr(txt))

# # ASCII encode
# text = "Hello"
# ascii_byte = text.encode("ascii") 
# print(ascii_byte)

# text = "ñ, €, 中"
# acii_bytes = text.encode("utf-8") # you need to use (UTF-8) with special characters. .encode("utf-8")or not .encode() 
# print(bytes(acii_bytes))

# # both built in method
# def is_swap(x):
#     return x.replace("h","H").swapcase()
# print(is_swap("hello"))

# # Other operators
# # Membership operators: in, not in
# a = [1, 2, 3]
# print(1 in a)
# print(1 not in a)
# print(4 in a)
# print(4 not in a)


# ###
# # lec slides practice
# num1 = 5
# num2 = 25

# if num1 < num2:
#     value = num1 + num2
# else:
#     value = num2 - num1
# print(value)

#                 #same output
# value = num1 + num2 if num1 < num2 else num1 - num2
# print(value)

  
# # not operator

# num1 = 45.6
# num2 = True

# if not num2 and num1 >30:
#     print("Selected")
# else:
#     print("Not Selected")




# # simple calculation

# # Read input
# try:
#     a, operator, b = input().split()
#     a = float(a)
#     b = float(b)

# # Perform calculation based on operator

#     if operator == "+":
#         print(a + b)
#     elif operator == "-":
#         print(a - b)
#     elif operator == "*":
#         print(a * b)
#     elif operator == "/":
#         if b != 0:
#             print(a / b)
#         else:
#             print("Error: Division by zero is NOT allowed")
#     else:
#         print("Invalid operator! Use +, -, *, /")
        
# except ValueError:
#     print("Try again. Using with space.")



# # different outputs with while loop

# val = 1
# while val < 6:
#     print(val)
#     val += 2    # 1, 3, 5   # this means before increase value first print: 1, 1 + 2 = 3 ... 


# val = 1    
# while val < 6:
#     val += 2
#     print(val)  # 3, 5, 7  # this means after increase value first print: (1 + 2 = 3) 

# val = 1
# while val < 6:
#     val += 2
# print(val)  # 7     # 1 - true, 1 + 2 - true, 3 + 2 - true, "5 + 2 - FALSE" --> this stop point of loop then print it

# # Nested loop
# for i in range(1, 3):
#     for j in range(6, 8 ):
#         print("i: " + str(i) + "and" + "j: " + str(j))


# # Multiplication table
# number = int(input("Enter a number: "))

# for i in range(1, 13):
#     print(f"{number} * {i} = {number * i}")

# # find largest number
# numbers = [10, 20, 50, 80, 100]
# max_number = numbers[0]

# for num in numbers:
#     if num > max_number:
#         max_number = num
# print("The largest number:", max_number)

# # stars
# rows = 5
# #top half
# for i in range(rows, 0, -1):
#     for j in range(rows - i):
#         print(" ", end="" )
#     for j in range(2 * i - 1):
#         print("*", end="")
#     print()
    
# #bottom half
# for i in range(2, rows + 1):
#     for j in range(rows - i):
#         print(" ", end="")
#     for j in range(2 * i - 1):
#         print("*", end="")
#     print()


# # stars
# rows = 7
# i = 0

# while i < rows:
        
        
#     #Letter B
#     if i == 0 or i == 3 or i == 6:
#         print("*****  ", end="  ") #top middle bottom
#     else:
#         print("*    * ", end="  ")

#     #Letter I
#     if i == 0 or i == 6:
#         print(" *****", end="  ")  # Top and bottom
#     else:
#         print("   *", end="    ")

#     #Letter T
#     if i == 0:
#         print("    ***** " )
#     else:
#         print("      *" )

#     i += 1




# # is_undergraduate = True
# # is_scholarship = False
# # if is_undergraduate:
# #     if is_scholarship:
# #         print("An undergraduate with a scholarship")
# #     else:
# #         print("An undergraduate without scholarship")
# # else:
# #     print("NOT an undergraduate")


# # numone = 5
# # numtwo = 25
# # value = numone + numtwo if numone < numtwo else numtwo - numone
# # print(value)

# # battery_avg = 45.6  
# # wickets_taken =52
# # if battery_avg >35 and wickets_taken >= 30:
# #     print("Select")
# # else:
# #     print("NOT select")


# # price = 200
# # if price <= 100:
# #     pass
# # else:
# #     print("No Discount")


# # for i in range(10, 2, -4):
# #     print(i)


# # val = 0
# # while val < 20:
# #     print(val)
# #     val += 2
   

# # val = 1                     # 1, 3, 5
# # while val < 6:
# #     print(val)
# #     val += 2


# # val = 1                      # 3, 5, 7
# # while val < 6:
# #     val += 2
# #     print(val)


# # val = 1                     # 7
# # while val < 6:
# #     val += 2
# # print(val)


# # val = 6
# # while val >2:
# #     print(val)
# #     val -= 2


# # val = 6
# # while val > 2:
# #     val -= 2
# #     print(val)
    


# # for i in range (1,5):
# #     if i == 3:
# #         break
# #     print(i)


# # i = 0
# # while i < 5:
# #     i += 1
# #     if i == 3:
# #         continue
# #     print(i)
   

# # for i in range (3):
# #     print(i)
# # else:
# #     print("End")


# # for i in range(4):
# #     if i == 2:
# #         continue
# #     print(i)
# # else:
# #     print("End")



# # number = 2
# # for i in range(1,13):
# #     print(f"{number} * {i} = {number * i}")



# # names = ["apple", "banana", "cherry"]
# # print(",".join(names)) 


# i = 6                 # option 1
# while i > 0:
#     i -= 1
#     if i == 3:                                #(option 1 and 2 only right
#         continue                                      #after print() 
#     print(i)                                               # i -= 1 is not right)


#                                                     #i = 6             # this is not correct
# i = 6                   # option 2                # while i > 0:
# while i > 0:                                      # i -= 1
#     if i == 3:                                    # if i == 3:
#         i -= 1                                    #       continue 
#         continue                                  # print(i)
#     print(i)                                      # i -= 1
#     i -= 1                                                         



# i = ["p","y","t","h","o","n"]

# for j in i:
#     print(j, end="")




# # tuple element remove
# colors = ('red', 'blue', 'green', 'yellow')
# colors_remove= list(colors)
# colors_remove.remove('red')
# colors = tuple(colors_remove)
# print(colors)


# # int print
# val1 = "10.5"
# print(int(float(val1)))



# # string convert int
# val1 = "10.5"
# print(float(val1))   # 10.5  (convert to float first)
# print(int(float(val1)))  # 10   (convert to int after float)




##################################################################################
# print list and remove brackets and with comma and fullstop

thislist = ['apple', 'banana', 'mango', 'cherry','kiwi','melon']

# print(', '.join(thislist), end='.')
# print(thislist[1])
# print(thislist[-1])
# print(thislist[1:5])
# print(thislist[-6:-1])
# print(thislist[:-1])
# print(thislist[-4:])
# print(thislist[:2])
# print(thislist[2:])
# print('apple' in thislist)    #True and False check

# # add
# thislist[1] = 'jumbo'                          # if we use brackets inside it print again brackets
# print(thislist)

# # add
# thislist.append('jumbo')
# print(thislist)

# add
# thislist.insert(0, 'jumbo')
# print(thislist)

# thislist[1:4] = ['jumbo', 'lowi']
# print(thislist)

# thislist[1:4] = ['jumbo']                # this brackets needed and if it not print j, a, m, b, o like this
# print(thislist)

# extendlist = ['jumbo', 'guava']
# thislist.extend(extendlist)   ############
# print(thislist)

# # write as tuple and then print as list
# extendlist = ('jumbo', 'guava')
# thislist.extend(extendlist)   ############
# print(thislist)

# # remove
# thislist.remove('banana')
# print(thislist)

# # remove
# thislist.pop(1)
# print(thislist)

# #remove
# del thislist[0]
# print(thislist)

# #remove
# del thislist[0:4]
# print(thislist)

# # clear-list
# thislist.clear()
# print(thislist)


# use loops

# for x in thislist:
#     print(x)

# for x in range(len(thislist)):  #if we append something print with 
#     print(thislist[x])

# i = 0
# while i < len(thislist):
#     print(thislist[i])
#     i += 1  
#####################################################################################


# # output 23
# val = 12 - 4 + 4 / 2
# print(int(val/3) + float(val * 2))


# # 225.0
# fee_per_day = 10
# day_late = 25
# discount = 10

# late_fee = fee_per_day * day_late

# if late_fee <= 250:
#     late_fee = late_fee - (late_fee * discount/100)
#     print("the final fee: ", late_fee)


# # output 8.0
# val = 2 * (8 - 4) / 2 - 1
# print(float(val*3)- int(val/2))


# # 160.0
# fee_per_day = 50
# day_late = 4
# discount = 20

# late_fee = fee_per_day * day_late

# if late_fee < 350:
#     late_fee = late_fee - (late_fee * discount/100)
#     print("the final fee: ", late_fee)


