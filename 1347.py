from collections import Counter 
class Solution(object):
    def minSteps(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: int
        """
        count=1
        t1=list(t)
        s1=list(s)
        
        cs=Counter(s1)
        ct=Counter(t1)
        if cs==ct:
            return 0 
        for i in range(len(t)):
            x=cs[s1[i]]
            print(x)
            tt=ct[t1[i]]
            print(tt)
            
            if t[i]not in s1  :
                count+=1
            else:count+= abs(tt-x)
        return count 
        

from collections import Counter

class Solution:
    def minSteps(self, s: str, t: str) -> int:
        cs = Counter(s)
        ct = Counter(t)
        steps = 0
        
        # For each letter in s, calculate missing letters in t
        for i in cs:
            if i in ct:
                if cs[i] > ct[i]:
                    steps += cs[i] - ct[i]
                # we do need  else: cs[i]<ct[i] 
           
            else:
                steps += cs[i]  # all occurrences missing in t
        

        return steps
 # work perfet if ct[i]<cs[i]
        #s=ttt t=tdd  s=tdd t=ttt sst btt
for i in ct:           # loop over letters in t
    if i in cs:        # does s have this letter?
        if ct[i] > cs[i]:   # does t have more than s?
            count += ct[i] - cs[i]  # count the extra letters
    else:
        count += ct[i]  # t has letters not in s → all of them are extra
return count
Shortages are automatically handled because every replacement fixes both a missing letter in s and an extra letter in t.
