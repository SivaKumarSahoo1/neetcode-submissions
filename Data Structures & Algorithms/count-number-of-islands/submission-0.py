class Solution:
    def dfs(self,grid,visited,i,j,direction):
        for x,y in direction:
            if(i+x>=0 and i+x<len(grid) and j+y>=0 and j+y<len(grid[0]) and visited[i+x][j+y]==False and grid[i+x][j+y]=='1'):
                visited[i+x][j+y]=True
                self.dfs(grid,visited,i+x,j+y,direction)
        return

    def numIslands(self, grid: List[List[str]]) -> int:
        direction=[(-1,0),(0,1),(1,0),(0,-1)]
        visited=[[False for _ in range(len(grid[0]))] for _ in range(len(grid))]
        count=0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if( not visited[i][j] and grid[i][j]=='1'):
                    visited[i][j]=True
                    self.dfs(grid,visited,i,j,direction)
                    count+=1
        return count