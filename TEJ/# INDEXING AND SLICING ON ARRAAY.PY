# INDEXING AND SLICING ON ARRAAY.PY:
1.
#import array
#nums=array.array('i),[1,4,5,6,9,7]
#print(nums[0])
#print(nums[-1])

2.
#import array
#nums=array.array('i',[2,3,4,5])
#print(nums[2:5])

3.
#import array
#nums=array.array('i',[3,6,9,5,8,])
#print(nums[-4:-1])

4.
#import array
#nums =array.array('i',[4,5,7,8,9])
#print(nums[::2])

5.
#import array 
#arr = array.array('i',[5,10,15,2,0,25,30])
#slice_arr =arr[:4]
#total =0 
#for num in slice_arr:
#  total += num
  #  print("sliced_array:",slice_arr)
   # print("sum:",total)
    
6.
#import array
#nums = array.array('i',[23,45,67,89,90])
#print(nums[::-1])

# basic operations on array:
import array
nums =array.array('i',[3,4,5,6,8,9])
print(len(nums))
print(sum(nums))
print(max(nums))
print(min(nums))