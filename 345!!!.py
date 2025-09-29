class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        dict1={}
        v='aeiouAEIOU'
        
        new=list(s)
        left=0
       
        for j in  range(len(new)):
            
            if new[j] in v:
                dict1[j]=new[j]
        right=len(dict1)-1
        keys=sorted(dict1.keys()) # create keys varible that can loop the inside the keys() the keys is only reutrn full list key 
        # want to get individually need to do loop with keys[index] 0-4 becuse keys can have index 
        while left<right: 
            leftk=keys[left] 
            rightk=keys[right]

            # dict1 [1] this left k give the right key , we can just use the index left or right form for loop is not the real key it cant be loop 
           
            for key, value in dict1.items():
    print(f"Key: {key}, Value: {value}")
get th

            dict1[leftk],dict1[rightk]=dict1[rightk],dict1[leftk]
            left+=1
            right-=1
        for g in dict1: #loop the keys 
                new[g]=dict1[g]
                
                # change the vaules by that key vaule 
        
        return ''.join(new)
