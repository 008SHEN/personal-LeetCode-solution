class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """
        n=''
        for i in needle :
            n+=i
      
        if haystack.count(n) >=1:
            return haystack.index(n)
        else:
            return -1

class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """
        if not needle:
            return 0

        for i in range(len(haystack)+1- len(needle)): # this will loop for example  haystack="hello" needle="ll" loop will be 0123
            #so 0 check he 1 check 2l 2 check ll 3 checkl0    and this is why for i in range 4 
            for j in range(len(needle)):
                if haystack[i + j] != needle[j]:
                    #this will be 
                    break # only break j loop not effect i 
            else:
                return i  # If inner loop didn't break, full match found
        return -1
    

    class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """
        if not needle:
            return 0
        for i in range(len(haystack)+1-len(needle)):
            if haystack[i:i+len(needle)] == needle:
                return i #this i is first index of it 
        return -1