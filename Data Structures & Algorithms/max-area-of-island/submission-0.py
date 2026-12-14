class Solution:
    def dfs(self,grid,visited,i,j,directions):
        count=1
        for x,y in directions:
            if(i+x>=0 and i+x<len(grid) and j+y>=0 and j+y<len(grid[0]) and not visited[i+x][j+y] and grid[i+x][j+y]):
                visited[i+x][j+y]=True
                count+=self.dfs(grid,visited,i+x,j+y,directions)
        return count


    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        directions=[(-1,0),(0,1),(1,0),(0,-1)]
        visited=[[False for _ in range(len(grid[0]))] for _ in range(len(grid))]
        result=0
        for i in range(len(visited)):
            for j in range(len(visited[0])):
                if(not visited[i][j] and grid[i][j]==1):
                    visited[i][j]=True
                    result=max(result,self.dfs(grid,visited,i,j,directions))
        return result
        