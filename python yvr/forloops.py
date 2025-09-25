          #NUMBERS from 0 to 3
# for i in range(4):
#      print(i)
     
# #            #MULTIPLICATION
# num = 7
# print(f" -- multiplication Table for{num}")
# for i in range (1,11): 
#      print(f"{num} x {i}  = {num* i}")  
     
#        # sum of positive integers 
# num = 100
# total = 0 
# for i in range (1,100 +1):
#     total +=i
#     print ("sum of first ", 100 ,"positive integers is:" ,total)

    
#         #print even numbers
# for i in range (2,20,2):
#     print(i)

# #          #simple countdown
# for i in range (10):
#     print ( i)
    
#           #AREA of square and rectangle
# num1 = 2
# print(f"AREA of square: {num1 *num1}")
# num3 = 5    #lenght
# num4 = 10   #breadth
# print(f"AREA of rectangle: {num3 * num4}")
# pie = 3.14
# rad = 5 
# print(f"Area of circle : {pie * rad*rad}")

# #Break
# for num in range (1,10):
#     print("number:",num )     
#     if num == 5:
#         print("Breaking the loop at num 5")
#         break


# Find first even number 
num = [1,23,5,7,9,21,301,]
num.sort( )
for i in num:  
    if i %2 == 0:
          print("breaking loop at  first even number:")
          print(i)
          break 
else: 
        print("no even number")
        
#user input
while True:
       input_name = input("Enter 'exit'  to stop:")
       if input_name.lower() == 'exit':
             print("Exiting loop ......")                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    
             break
       else:    
        print("you entered:", input_name)

    
        
