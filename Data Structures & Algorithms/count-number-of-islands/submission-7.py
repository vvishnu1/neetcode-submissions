class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        
        rows = len(grid)
        columns = len(grid[0])

        num_islands = 0

        def bfs(i, j):
            queue = deque()
            queue.append((i, j))
            grid[i][j] = '2'
            while queue:
                row, column = queue.popleft()
                directions = [[0,1], [0, -1], [-1, 0], [1, 0]]
                for dr, dc in directions:
                    drr = row + dr
                    dcc = column + dc
                    if drr >= 0 and drr < rows and dcc >= 0 and dcc < columns and grid[drr][dcc] == '1':
                        grid[drr][dcc] = '2'
                        queue.append((drr, dcc))

        for i in range(rows):
            for j in range(columns):
                if grid[i][j] == '1':
                    num_islands += 1
                    bfs(i,j)
                else:
                    continue
                    
        return num_islands
