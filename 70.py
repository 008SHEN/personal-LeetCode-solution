class Solution(object):
    def climbStairs(self, n):
        if n < 2:
            return 0
        if n == 2:
            return 1  # [2]
        if n == 3:
            return 1  # [3]
        if n == 4:
            return 2  # [2+2], [4]

        a, b, c = 1, 1, 2  # ways(2), ways(3), ways(4)

        for i in range(5, n + 1):
            current = a + b + c  # ways(n) = ways(n-2) + ways(n-3) + ways(n-4)
            a = b
            b = c
            c = current

        return c

# | Variable | Meaning after loop iteration      |
# | -------- | --------------------------------- |
# | `a`      | ways to climb `(i - 1)` steps     |
# | `b`      | ways to climb `i` steps (current) |
