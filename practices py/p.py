#-7 ##
i = -1
j = 0
while i < j:
    i -= 3
    if i < -5:
        break      
print(i)


#-5 ##
val = 2
for i in range (2,6):
    for j in range (3,5):
        if i < j:
            val = val -i
print(val)




#-2  ###
i = -3
j = -2
if i < j:
    i += 1
    while i < -1 :
        break
print(i)



#5 ##
val = 0
for i in range (3,6):
    for j in range (4,5):
        if i > j:
            val = val + i
print(val)


# 2  ##
v_one = 5
v_two = 3
v_two = v_one - v_two
print(v_two) 

#8  ##
v_one = 5
v_two = 3
v_two = v_one + v_two
print(v_two)


#12.5  ##
v_one = 10
v_two = 2.5
v_two = v_one + v_two if v_one else v_two
print(v_two)


#8 ###
v_one = 5
v_two = 3
v_two = v_one - v_two if v_one == v_two else v_one + v_two 
print(v_two)



#12.5
v_one = 10
v_two = 2.5
v_two = v_one + v_two if v_one != v_two else v_one-v_two
print(v_two)