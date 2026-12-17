class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        rows = len(grid)
        columns = len(grid[0])

        num_islands = 0

        def dfs(i, j):
            if i < 0 or i >= rows or j < 0 or j >= columns or grid[i][j] != '1':
                return
            
            grid[i][j] = '2'
            dfs(i, j + 1)
            dfs(i, j - 1)
            dfs(i + 1, j)
            dfs(i - 1, j)

        for i in range(rows):
            for j in range(columns):
                if grid[i][j] == '1':
                    num_islands += 1
                    dfs(i, j)
                else:
                    continue
        
        return num_islands

        
        
        