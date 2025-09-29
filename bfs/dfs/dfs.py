’ll use the tiny 2-node cycle (1 ↔ 2) and the good DFS:

oldToNew = {}  # memo: original -> clone

def dfs(node):
    if node in oldToNew:              # <-- STOP sign (memo/base)
        return oldToNew[node]

    copy = Node(node.val)             # new object (same val)
    oldToNew[node] = copy             # mark visited BEFORE recursing

    for nei in node.neighbors:        # recurse to get neighbor clones
        copy.neighbors.append(dfs(nei))

    return copy                       # bubble the clone back up
Suppose:
1.neighbors = [2]

2.neighbors = [1]

Call–stack movie (good DFS with memo)

Legend:

Stack shows the chain of active calls (top = right).

o2n is oldToNew map (original → clone).

Each “append(dfs(nei))” first calls dfs(nei), then appends the returned clone.

Step 1

Action: dfs(1) is called
Stack: [dfs(1)]
o2n: {}

1 not in map → make 1′, save {1: 1′}

Loop neighbors of 1 → only 2 → do append(dfs(2)) → call dfs(2)

Step 2

Action: enter dfs(2) (called from inside dfs(1))
Stack: [dfs(1), dfs(2)]
o2n: {1: 1′}

2 not in map → make 2′, save {1: 1′, 2: 2′}

Loop neighbors of 2 → only 1 → do append(dfs(1)) → call dfs(1)

Step 3 ⟵ STOP sign triggers here

Action: enter dfs(1) again (called from inside dfs(2))
Stack: [dfs(1), dfs(2), dfs(1)]
o2n: {1: 1′, 2: 2′}

1 IS in map → return oldToNew[1] → returns 1′ immediately to the line append(dfs(1)) inside dfs(2).

Step 4 (unwinding begins)

Back in dfs(2) at the call site:

We just got 1′ from dfs(1) → do 2′.neighbors.append(1′)

Loop over 2’s neighbors is done → dfs(2) returns 2′ to dfs(1)’s call site (append(dfs(2)))

Step 5

Back in dfs(1):

We just got 2′ → do 1′.neighbors.append(2′)

Neighbor loop done → dfs(1) returns 1′ to the original caller (e.g., cloneGraph)

Resulting clones

1′.neighbors = [2′]

2′.neighbors = [1′]

Why no infinite loop?
Because at Step 3, the second time we touch node 1, the memo check returns immediately instead of recursing back to dfs(2) again. That breaks the back-and-forth bounce, and the stack starts unwinding (returning) cleanly: dfs(1) ← dfs(2) ← dfs(1)
so when do dfs or bfs they have hiden stack () to track , after every thing donw stack will pop until the first vaule left . which always 
return the start point 
键在于：备忘录检查在任何递归之前运行，因此第二次遇到节点时， dfs 不会继续深入——它只是立即返回到调用点。正是这个立即返回“打破”了循环，让堆栈得以展开。

copy.neighbors.append(dfs(nei)) Python 首先计算 dfs(nei)： 
如果 nei 是新的，则递归扩展（仅针对该节点扩展一次）。 如果 nei 已被发现，则触发备忘检查并立即返回（无需新的递归）。

this wil cause loop forever :
if node in oldToNew: 
    return oldToNew[node] # this will 在环里来回互相调用，永远到不了返回。
You return from dfs(nei) to its caller — the call site on that line. In other words:

Parent frame is running: copy.neighbors.append( dfs(nei) )

It pauses to run dfs(nei)
如果没有备忘录检查，在无向图（例如 LeetCode 133）上，dfs(nei)会永远来回反弹（例如dfs(1) → dfs(2) → dfs(1) → …）。
因为append(dfs(nei))必须等待返回dfs(nei)，append 永远不会运行，最终你会得到RecursionError。

只要我调用 return oldToNew[node] 它就会返回到 之前点位

dfs(1)
  - make 1′, remember {1:1′}
  - need neighbor of 1 → call dfs(2)

    dfs(2)
      - make 2′, remember {1:1′, 2:2′}
      - need neighbor of 2 → call dfs(1)

        dfs(1)     <-- memo hit (1 already seen)
          return 1′  ←───────────────┐
                                     │ (goes back to the caller: dfs(2))
      append 1′ to 2′.neighbors
      return 2′  ←────────────────────┘ (back to dfs(1))

  append 2′ to 1′.neighbors
  return 1′
