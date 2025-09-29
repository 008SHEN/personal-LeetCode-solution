class Solution(object):
    def maxFreq(self, s, maxLetters, minSize, maxSize):
        dict1 = {}
        total = 0
        left = 0
        word = ""

        for right in range(len(s)):
            word += s[right]   # grow window

            # when window gets bigger than minSize, shrink from left
            if right - left + 1 > minSize:
                 #when word be "abcd"
                 # this word=word[1:]
                 #will shink to "bcd"
                #then next time word be "bcde"
                #  word = word[1:] will be cde
                word = word[1:] # beucse every time it asgin the new string  so it alway will remove liek this 
                #every time is bigger is always the 1 stirng bigger so we use [1:] to skip remove the first index and left move froward 
                #word="abc"
                
                  # maksure this is alway the minsize window
                  # when the windowsize bigger than minsize which when is minszie+1 we can use  word = word[1:] to maintain is stay minszie 
                left += 1
            # check only when window size == minSize
          
            if right - left + 1 == minSize:
                set1 = set(word)
                if len(set1) <= maxLetters:
                    if word not in dict1:
                        dict1[word] = 1
                    else:
                        dict1[word] += 1
                    total = max(total, dict1[word])

        return total

