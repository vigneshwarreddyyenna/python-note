
                               #COLLECTION DATA TYPES

#1 LIST#

# fruits = [ 'apple', 'banana','mango'] 
# print (fruits)
# #output = [ 'apple', 'banana','mango']

# # adding an element
# fruits.append('orange')
# print(fruits)
# #output =[ 'apple', 'banana','mango','orange']

# #remove an element
# fruits.remove('apple') 
# print(fruits)
# #output =[ 'banana','mango']

# #change an element
# fruits [1] = 'grapes'
# print(fruits)
# #output = ['apple','grapes','mango'] 

# # access elements from alist
# fruits = ['apple', 'banana','mango','grapes','orange'] 
# print(fruits[0])#1st fruit
# print(fruits[-1])#last fruit
               

# # sort the list
# numbers =[5,9,7,2,4,1]
# numbers.sort ()
# print(numbers)
# #output : [1,2,4,5,7,9]



# BOOKS = ['english','math','science','physics','telugu']
# print ('hindi' in BOOKS)


# NAMES_OF_PLAYERS = ['bannu','babblu','pandu','nanni']
# player = str (input("enter your name:"))
# if player in NAMES_OF_PLAYERS:
#     print ("you are in game")
# else:
#     print("you are not in game")         
     
     
#     #2 #TUPLE#
# colors = ( 'green','white','blue','pink','voilet')
# print(colors)  

# # 3 #SLICING
# fruits = ('apple','banana','mango','grapes','orange')
# print(fruits[1:3])
# # slice from index 1to3 (does not include index 3)

# print(fruits[:3])
# #slice from index  2to end



# print(fruits[2:])
# #slice from index 2to end

# print(fruits [::2])
# #step slicing (2nd element)

# print(fruits [::-1])
# #reverse tuple
  
  
#   #4#COUNT METHOD  
# numbers = (1,2,3,2,1,2)
# count_2 = numbers.count(2) 
# print(count_2)

# #5#INDEX METHOD
# fruits  = ('apple','banana','mango','grapes','apple')
# index_apple = fruits.index('apple')
# print(index_apple)

#SKIP NEGATIVE NUMBERS
numbers = [1,-3,30,-5,3,4,-6]
for num in numbers:
    if num %3== 0:
        continue       
    print(num)
    
for number in range (1,5): 
  if number ==2:
    pass 
  print("Number",number)     