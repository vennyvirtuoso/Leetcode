# | Tree                 | Children | Ordering Rule               | Common Use                                      |
# | -------------------- | -------- | --------------------------- | ----------------------------------------------- |
# | General Tree         | Any      | None                        | Hierarchies (file systems, organization charts) |
# | Binary Tree          | ≤2       | None                        | Foundation for many tree structures             |
# | Full Binary Tree     | 0 or 2   | None                        | Theoretical properties                          |
# | Complete Binary Tree | ≤2       | Filled left-to-right        | Heaps                                           |
# | Perfect Binary Tree  | ≤2       | All levels full             | Theoretical properties                          |
# | Balanced Tree        | ≤2       | Height kept small           | Efficient operations                            |
# | Binary Search Tree   | ≤2       | Left < Root < Right         | Searching                                       |
# | AVL Tree             | ≤2       | BST + strict balancing      | Fast lookups                                    |
# | Red-Black Tree       | ≤2       | BST + color rules           | `std::map`, `std::set`                          |
# | Heap                 | ≤2       | Parent ≤/≥ Children         | Priority queues                                 |
# | Trie                 | Many     | Characters                  | Strings, autocomplete                           |
# | Segment Tree         | 2        | Range values                | Range queries                                   |
# | Fenwick Tree         | Implicit | Prefix sums                 | Efficient cumulative queries                    |
# | B Tree               | Many     | Sorted keys                 | Databases                                       |
# | B+ Tree              | Many     | Sorted keys, data at leaves | Databases, file systems                         |
import datetime
import dataclasses
from math import inf
class Solution:
    def findSafeWalk(self, grid: List[List[int]], health: int) -> bool:
        m = len(grid)
        n = len(grid[0])
        min_cost =[[float(inf) for _ in range(n)] for _ in range(m)]
        min_cost[0][0]=grid[0][0]
        from collections import deque
        dq = deque()
        dq.append((0,0))
        while(dq):
            index = dq.popleft()
            i=index[0]
            j=index[1]
            new_cost = None
            for dx,dy in [(0,1),(1,0),(0,-1),(-1,0)]:
                if i+dx>=m or i+dx<0 or j+dy<0 or j+dy>=n:
                    continue

                elif (new_cost := min_cost[i][j]+ grid[i+dx][j+dy]) < min_cost[i+dx][j+dy]:
                    min_cost[i+dx][j+dy]=new_cost
                    if grid[i+dx][j+dy] == 0:
                        dq.appendleft((i+dx,j+dy))
                    else:
                        dq.append((i+dx,j+dy))
        
        if min_cost[m-1][n-1] < health:
            return True
        else:
            return False

