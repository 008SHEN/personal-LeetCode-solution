class Solution(object):
    def wordPattern(self, pattern, s):
        """
        :type pattern: str
        :type s: str
        :rtype: bool
        """
        word = s.split()
        if len(pattern) != len(word):
            return False

        dict2 = {}
        used = []

        j = 0
        for i in pattern:

            if i not in dict2:
                #so for example a vaule dog in used 
                # second loop is  b and when it go in here 
                # it check the vaule dog is in used means b will return false
                if word[j] in used:
                    return False
                dict2[i] = word[j] # assgin the key to vaule like this a:dog 
                used.append(word[j])# update the table words used 

                
            else:
                if dict2[i] != word[j]: # 
                    return False
            j += 1
            # if the i is same vaule it add 1
        
        return True
