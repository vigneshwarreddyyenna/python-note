num1 = int (input("Enter first integer: "))
num2 = int (input ("Enter second integer:"))
   
#Bitwise AND    
bitwise_and = num1 & num2

#Bitwise OR 
bitwise_or = num1 | num2

#Bitwise XOR
bitwise_xor = num1 ^ num2

#Bitwise NOT
bitwise_not_num1 = ~num1
bitwise_not_num2 =~ num2
 
 #Bitwise left shfit
left_shift = num1 << 1

#Bitwise right shift
right_shift = num2 >>2

print (f"\n Bitwise AND of {num1} & {num2} = {bitwise_and}") 
print(f"\n Biwise OR of {num1} | {num2} = {bitwise_or}")
print (f"\n BItwise XOR of {num1} ^ {num2} = {bitwise_xor}")
print(f"\n Bitwise NOt of {num1} = {bitwise_not_num1}")
print(f"\nBitwise NOt of {num2}={bitwise_not_num2}")
print(f"\n Bitwiseleft shift of {num1} << 1 = {left_shift}")
print(f"\n Bitwise right shift of {num2}>>2 ={right_shift}")