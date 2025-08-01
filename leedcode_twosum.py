class solution:
    def twosum(self,nums,target):
        
        seen = {}
        for i,num in enumerate(nums):# reason use i, num all bcuse enumerate print out 2 vaule their index and element like (0,2 )
         #enumerate(nums) gives you two things for each step:
         # The index (position) of the item in the list — that’s i , The value of the item at that position — that’s num
             # use enumerate can print out element and index same time like this (0, 2)(1, 7) we use hash map cause if can 
            # just look the element to find the reuslt unlike list it need read one by one from start 
            # list need go one by one 。
            # so first we go 0,2 and it go in to seen {2,0} then use if to check next number and check 7  , 9-7=2 and is 2
            # 2= seen{2,0}so we add 7 in  seen{7,1} bascilly we add them in and check if the reuslt is equal to the perious number
             result=target -num 
             if result in seen:
                #return[seen]   # [{11: 0, 7: 1}] output
                return[seen[result],i] # so this return  ,  #  seen[result] will return to index of 7 which is 1, i = 4 which is 2 index location  it stop at i return out 
                
             seen[num]=i # this is the syntax way  to update the dictinoary.  it as a key in dictionary and set its value to i which is the  index 
            # example 
            #seen = {}               # create empty dictionary
            #for i, num in enumerate([11, 7, 2, 15]):
             #seen[num] = i       # update it every loop it wil add a key 11 and is equal to the vaule 0 which in seen look like this {11:0}
            #print(seen)         # show how it changes
    #{11: 0}
#{11: 0, 7: 1}
#{11: 0, 7: 1, 2: 2}
#11: 0, 7: 1, 2: 2, 15: 3}

s =  solution()
nums = [11, 7, 4, 15,2]
target = 9      

print(s.twosum(nums, target))  # Output: [0, 1] this is out put :return[seen[result],i]  print(s.twosum(nums, target))

next_number = previous_number + number_before_that


