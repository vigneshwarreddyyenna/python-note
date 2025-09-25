# loops: when we want repeat same lines ofncode multiple time we use loops
# for i in range(1,7):
#        print(i)
       
       
# 13+1=4+1=5   =
# 1st-----------     1 ==> i = 1
# 2nd-----------    2 ==> i=2:
# 3rd------------   3==>i=3:
# 4th-------------4==>i=4:
# 5th--------------5==>i=5:   
# count  = 0
# while count <=10:
#          print(count)
#          count+= 1;# (count=count+)
         
         # If staements(1)
# score = 95 
# if score > 90: 
#   print (" excellent you  have earned  A .\n  ")
  
# (2)   else if ladder 
# marks = 10
# while marks!=0:         
#         marks = int( input("enter marks:"))
#         if marks>90: 
#           print("grade A")
#         elif marks>80:
#           print("grade B")
#         elif marks > 50:
#           print("grade C")
#         else :
            # print("FAIL")
      
# score = 78
# if score > 90 :
#     grade = "A"
# elif score > 80:
#      grade = "B"
# elif score > 70 :
#      grade = "C"
# elif score > 60 :
#      grade  = " D"
# else :
#       grade ="F" 
      
# print (" THE IF - ELIF ELSE STATEMENT")
# print (f" A score  of (score) gets a grade of (grade)." )   # f -string or formatted string 
# print (f" A score of " + str (score ) + " gets a grade of" + (grade) + ".\n ")


# NESTED IF -ELSE STATEMENT
# num = 56
# if num > 0:
#    if num > 25 : 
#       if num > 50 : 
#          if num > 75 : 
#              print ("thr Nested IF -ELSE statement ")
#              print (f"{num}is greater than  75 . \n")
#          else :
#            print (f"{num} is not grater than 75 .\n")
#       else:
#             print (f"{num} is not grater than 75 .\n")
#    else :
#            print (f"{num} is not grater than 75 .\n")
# else : 
#              print ( " the Nested IF -ELSE statement")
#              print (f"{num} is not grater than 75 .\n") 
                
           
                #ELECTRICITY BILL     
def calculate_bill (units):
     if units <= 100 :
        bill = units *5 
     elif units <= 200 : 
        bill = 100 * 5 + (units -100 )* 7
     else :
        bill = 100 *5 + 100* 7 +(units - 200 )*10
        return bill 
     
units_consumed = int (input("Enter the number  of electricity units consumed :"))

total_bill = calculate_bill (units_consumed)
print (f"The total electricity bill is {total_bill}")
