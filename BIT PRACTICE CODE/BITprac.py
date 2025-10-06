#step 1 : Addition
num1 = 5
num2 = 7
sum_part = num1 + num2 #(5+7)
#print(sum_part)

#sum_part multiply by 3
first_part = sum_part * 3 #(5 + 7) * 3
#print(first_part)

#step 2 : fraction
num3 = 4
num4 = 2
second_part = num3 / num4
#print(int(second_part)) # 4 / 2

# step 3 : multiplication
num5 = 8 
num6 = 2
third_part = num5 * num6 # (8 * 2)
#print(third_part)

# step 4 : exponent
num7 = 5**2
fourth_part = num7
#print(fourth_part) # (5 ^ 2)

# step 4 : last fraction part
num8 = 15
num9 = 3
fifth_part = num8 / num9
#print(int(fourth_part)) # (15 / 3)

# Last result
final_result = first_part - second_part + third_part - fourth_part + fifth_part
print("The result of the expression is: ",final_result) # (5+7)*3 - 4/2 + (8*2) - 5^2 + 15/3

