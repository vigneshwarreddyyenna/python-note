#integer array 
import array 
numbers = array.array('i',[1,2,3,4,5])
print (numbers)

#flaot array 
import array 
flaots = array.array('f',[1.1,2.2,3.3])

#OPERATION ON ARRAY
# Accessing elements (indexing)
import array 
nums= array.array ('i',[10,20,30,40])
print(nums[0])
print(nums[2]) 
#2slicing arrayy 
import array 
nums = array.array('i',[10,20,30,40,50])
print(nums[1:4])

#adding elements
import array
nums = array.array('i',[1,2,3])
nums.append(4)
print(nums)
#insert specific index
nums.insert (1,10)
print(nums)


#4 REMOVING ELEMENTS 
nums.remove(10)
print(nums)
#removing elements by index 
del nums[0]
print(nums)


#basic operations on array
import array
numbers = array.array('i',[1,3,4,5,6,7,2])
print(len(numbers))#LENGHT

print(sum(numbers))#SUM

print(max(numbers))#MAX

print(min(numbers))#MIN

#1
nums = array.array('i',[1,2,3,4,5,6])
print(nums[0])
print(nums[5])#or print(nums[-1])

#2
print(nums[2:5])

#3
print(nums[-5:-1])


#4
print(nums[0::2])

#5
numbers =array.array('i',[5,10,15,20,25,30])
print(numbers[0:4])
first_four =numbers[:4]
sum = 0 
for num in first_four:
    sum +=num
print(sum)

#6
print(numbers[::-1])