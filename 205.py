# class Solution(object):
#     def isIsomorphic(self, s, t):
#         """
#         :type s: str
#         :type t: str
#         :rtype: bool
#         """
#         m1 = {}
#         m2 = {}
#         for i in range(len(s)):
#             if s[i] not in m1:
#                 m1[s[i]] = i
#             if t[i] not in m2:
#                 m2[t[i]] = i
#             if m1[s[i]] != m2[t[i]]: # this will check all loop element then return vaule unlike if you write like == it only chcek one condation and only return once
#                 return False

#         return True



# | i | s\[i] | t\[i] | m1        | m2       | Result                    |
# | - | ----- | ----- | --------- | -------- | ------------------------- |
# | 0 | `'f'` | `'b'` | {'f': 0}  | {'b': 0} | ✅       both 0                  |
# | 1 | `'o'` | `'a'` | {'o': 1}  | {'a': 1} | ✅                         |
# | 2 | `'o'` | `'r'` | no change | {'r': 2} | ❌ `1 != 2` → return False |
dct={'bufan':12,'ming':1,'lee':22}
dc2=list((dct).values()) # cover to list # the dict dont have index feature 
dc1=list((dct).keys())
print(dc1)
print (dc2) # this can get the  vaules 
