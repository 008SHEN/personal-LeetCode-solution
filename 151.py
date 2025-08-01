class Solution(object):
    def reverseWords(self, s):
        words1 = s.strip() # remove the front and back spaces
        words=words1.split() #Automatically removes extra spaces between words when using split() with no arguments.

        return " ".join(reversed(words))