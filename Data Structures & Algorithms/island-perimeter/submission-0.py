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
   
        