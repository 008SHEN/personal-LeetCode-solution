class Solution(object):
    def countCharacters(self, words, chars):
        """
        :type words: List[str]
        :type chars: str
        :rtype: int
        """
        dict1copy = {}
        stack = []
        count = 0

        # push all words to stack
        for w in words:
            stack.append(w)

        # build original char counts
        for c in chars:
            if c not in dict1copy:
                dict1copy[c] = 1
            else:
                dict1copy[c] += 1

        while stack:
            word = stack[-1]
            dict1 = dict1copy.copy()  # reset char counts for this word
            failed = False

            for ch in word:
                if ch not in dict1:
                    failed = True
                    break
                dict1[ch] -= 1
                if dict1[ch] == 0:
                    del dict1[ch]  # delete when count reaches 0

            if not failed:
                count += len(word)

            stack.pop()  # remove word from stack

        return count
