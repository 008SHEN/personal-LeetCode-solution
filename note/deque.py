from collections import deque

s1 = "abc"
new = deque(s1)

new.appendleft("z")   # adds "z" to the left
print(new)            # deque(['z', 'a', 'b', 'c'])

new.popleft()         # removes 'z'
print(new)            # deque(['a', 'b', 'c'])
