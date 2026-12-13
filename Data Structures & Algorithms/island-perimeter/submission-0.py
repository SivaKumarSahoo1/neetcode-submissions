# Tag: Simple
# Date: 12-12-2026
# Sticky Note: Grid BFS / DFS Pattern

# • Clues: 2D grid + 4-directional moves + "island", "region", "area", "connected", or "flood".
# • Default Choice: Iterative BFS (collections.deque) — avoids Python's 1000 recursion limit and handles shortest paths automatically.
# • Golden Rule: Mark cells visited on enqueue (right when you .append()), never on .popleft(), to prevent duplicate queue entries.

# Question:- https://leetcode.com/problems/island-perimeter/description/

# Time complexity: O(n*m) where n is the number of rows and m is the number of columns in the grid. as we are traversing the entire grid once.

# dfs approach
class Solution:
    def dfs(self,i,j,grid,direction):
        grid[i][j]=-1
        value=0
        for x,y in direction:
            if(i+x>=0 and i+x<len(grid) and j+y>=0 and j+y<len(grid[i])):
                if(grid[i+x][j+y]==1):
                    value+=self.dfs(i+x,j+y,grid,direction)
                elif(grid[i+x][j+y]==0):
                    value+=1
            else:
                value+=1
        return value
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        direction=[(-1,0),(0,1),(1,0),(0,-1)]
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if(grid[i][j]==1):
                    return self.dfs(i,j,grid,direction)



# bfs approach
from collections import deque
class Solution:
    def bfs(self, i, j, grid, direction, queue):
        queue.append((i, j))
        grid[i][j] = -1
        value = 0
        while len(queue) > 0:
            i, j = queue.popleft()
            for x,y in direction:
                if(i+x>=0 and i+x<len(grid) and j+y>=0 and j+y<len(grid[i])):
                    if(grid[i+x][j+y]==1):
                        queue.append((i+x,j+y))
                        grid[i+x][j+y]=-1
                    elif(grid[i+x][j+y]==0):
                        value+=1
                else:
                    value+=1
            
        return value
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        direction=[(-1,0),(0,1),(1,0),(0,-1)]
        queue=deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if(grid[i][j]==1):
                    return self.bfs(i,j,grid,direction,queue)
   
        
   
        