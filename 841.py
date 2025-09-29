class Solution(object):
    def canVisitAllRooms(self, rooms):
        """
        :type rooms: List[List[int]]
        :rtype: bool
        """

        # Step 1: Create a set to track visited rooms
        visited = set()

        # Step 2: Define the DFS function
        def dfs(room_number):
            # Step 2.1: Mark this room as visited
            visited.add(room_number)

            # Step 2.2: Loop through all keys in this room
            for key in rooms[room_number]:
                # Step 2.3: If the room that this key opens is not visited
                if key not in visited:
                    # Go visit that room using DFS
                    dfs(key)

        # Step 3: Start DFS from room 0
        dfs(0)

        # Step 4: Check if we visited all rooms
        return len(visited) == len(rooms)



rooms = [[1, 2], [3], [], []]


def dfs(room): 1 
    visited.add(room) 0 1 
    for key in rooms[room]:  1, 2
        if key not in visited:
            dfs(key)
            # at room 3 no key 

dfs(0)
# call stack
dfs(0)
dfs(1)
dfs(3) #remove at room 3 no key 

the stack is in def(room ) every time def function it behind scence like this
dfs(0)
dfs(1)
dfs(3)
when like the key is visted ,it recall then function but it will start the function you called before which is dfs1 then pop remove dfs (3)
then stack be dfs(0) dfs(1)
             
            