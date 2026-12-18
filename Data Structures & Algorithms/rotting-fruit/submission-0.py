class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        num_fresh = 0
        minutes = 0
        rows = len(grid)
        columns = len(grid[0])
        queue = deque()
        for r in range(rows):
            for c in range(columns):
                if grid[r][c] == 1:
                    num_fresh += 1
                elif grid[r][c] == 2:
                    queue.append((r, c))
        
        while queue and num_fresh > 0:
            for i in range(len(queue)):
                row, col = queue.popleft()
                directions = [[0,1], [0, -1], [-1, 0], [1, 0]]
                for dr, dc in directions:
                    drr = row + dr
                    dcc = col + dc
                    if drr >= 0 and drr < rows and dcc >= 0 and dcc < columns and grid[drr][dcc] == 1:
                        grid[drr][dcc] = 2
                        num_fresh -= 1
                        queue.append((drr, dcc))
            
            minutes += 1

        if num_fresh > 0:
            return -1
        
        return minutes



        
        
        