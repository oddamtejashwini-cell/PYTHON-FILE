#1.list
#fruits = ['apple','banana','mango']
#print (fruits)

#adding of element.
#fruits.append('orange')
#print(fruits)

# removing an element from the list.
#fruits = ['apple','banana','mango','orange']
#fruits.remove('banana')
#print(fruits)

#changing an element.
#fruits[1]='grapes'
#print(fruits)

# access elements from a list.
#fruits=['apple','banana','mango','grapes','orange']
#print(fruits[0])
#print(fruits[-1])

# sort the list.
#numbers =[5,2,9,1,7]
#numbers.sort()
#print(numbers)

#fruits =['apple','banana','mango']
#if 'grapes' in fruits:
#    print("grapes are in the list")
#else:
 #   print("grapes are not  in the list")
 
 
#frist even numbers:
#numbers =[1,3,7,9,42,9,8,5]
#for num in numbers:
 #if num % 2== 0:
  #  print ("the frist even number found:", num)
#else:
    #print("no even numbers found")
    
    
numbers =[1,-4,-6,5,-8,0]
for num in numbers:
 if num <= 0 :
    continue
print("numbers:", numbers)