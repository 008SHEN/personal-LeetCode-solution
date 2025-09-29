class Solution(object):
    def canReach(self, arr, start):
        n = len(arr)
        visited = set()

        def dfs(i):
            # Out of bounds
            if i < 0 or i >= n:
                return False
            # Already visited
            if i in visited:
                return False
            # Found zero
            if arr[i] == 0:
                return True

            visited.add(i)  # mark as visited

            # Try both directions
            return dfs(i + arr[i]) or dfs(i - arr[i])

        return dfs(start)

          What happens if you replace return False with return 0 in DFS?
The logic will mostly still work the same because Python treats 0 as False in if or or conditions.

For example, in this code:

python
Copy
Edit
return dfs(i + arr[i]) or dfs(i - arr[i])
If dfs(...) returns 0, Python treats it as False in the or expression and continues.

Without seen
Imagine the calls are like a stack of boxes:

You start at dfs(0) → not 0 → try dfs(1)

At dfs(1) → not 0 → try dfs(2) → out of bounds → returns False

dfs(1) then tries dfs(0)

That dfs(0) is a new call, same as step 1, so it again tries dfs(1)

And we’re stuck in the 0 ↔ 1 loop forever.

