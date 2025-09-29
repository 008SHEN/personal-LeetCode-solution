class Solution(object):
    def checkInclusion(self, s1, s2):
        n, m = len(s1), len(s2)
        if n > m:
            return False
        # need: counts of s1
        need = {}
        for j in range(n):
            c = s1[j]
            if c not in need:
                need[c] = 1
            else:
                need[c] += 1
        # win: counts in current window of s2 (size up to n)
        win = {}
        left = 0
        for right in range(m):
            # expand with s2[right]
            c = s2[right]
            if c not in win:
                win[c] = 1
            else:
                win[c] += 1
            # shrink if window too big
            if right - left + 1 > n:
                left_char = s2[left]
                win[left_char] -= 1
                if win[left_char] == 0:
                    del win[left_char]
                left += 1
            # when window size == n, compare maps
            if right - left + 1 == n:
                if win == need:
                    return True
  
         # we need write    if right - left + 1 > n:beforeif right - left + 1 == n:# that way for example s1= ab s2= cab when ca is not ab next loop 
         #  the window (right-left+1)> len(s1) we remove the left 
         #so we left s2=ab then we check if they equal afther shrink 
        #  !!!
          if right - left + 1 == n:
        return False
