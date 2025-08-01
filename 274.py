class Solution(object):
    def hIndex(self, citations):
        n = len(citations)
        maxh = 0

        for i in range(1, n + 1):  # Check h from 1 to n
        # this for loop is print 1,2,3,4,5
        # but if you want access the element you can use ciations[i]but if is reach to 5 it will be error 
            count = 0 # set count 0 is for reset each time check , if above it wont rest the count to find each loop how many citation is
            #thats above the paper number 
            for c in citations:
                if c >= i:
                    count += 1
            if count >= i: #this runs only AFTER the inner loop is done
                maxh = i
        return maxh


“How high can I go where the number of papers is still ≥ that number of citations?” the key