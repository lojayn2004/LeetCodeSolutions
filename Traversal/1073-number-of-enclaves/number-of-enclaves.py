def is_boundry(i:int, j: int, n: int, m: int):
    return i == 0 or i == n - 1 or j == 0 or j == m -1

def dfs(i: int, j: int,grid: List[List[int]]):
        grid[i][j] = 0
        n = len(grid)
        m = len(grid[0])

        dx = [-1, 1, 0, 0]
        dy = [0, 0, -1, 1]

        for k in range(4): 
            nx = i + dx[k]
            ny = j + dy[k] 

            if nx >= 0 and nx < n and ny >= 0 and ny < m  and grid[nx][ny] == 1:
                dfs(nx, ny, grid)

class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:
        n = len(grid)
        m = len(grid[0])

        for i in range(n): 
            for j in range(m): 
               if is_boundry(i, j, n, m) and grid[i][j] == 1: 
                  dfs(i, j, grid)
        
        res = 0
        for i in range(n):
            for j in range(m): 
                res += grid[i][j]

        return res
        