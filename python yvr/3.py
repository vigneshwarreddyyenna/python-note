            # Checking whether num ids divisible by 3 or5

X = int (input ( "Enter A Number  :"))
if X%3 == 0 and X%5 ==0:
    print(f"YES ,{X}is divisible by 3 and 5")
elif X% 3 ==0 and X % 5 != 0:
    print ( f"NO,{X} is divisible by 3  and not by 5")
elif X%3 !=0 and X%5 == 0 :
    print (f"NO,{X} is divisible by 5 but not by 3")
else :    
    print (f"NO ,{X}Number is not divisible by 3 and 5")
   
