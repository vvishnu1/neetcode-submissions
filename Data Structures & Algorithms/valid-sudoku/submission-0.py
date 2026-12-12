class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for __ in range(9)]
        columns = [set() for __ in range(9)]
        grid = [set() for __ in range(9)]

        for row in range(9):
            for col in range(9):
                number = board[row][col]
                if number == '.':
                    continue
                grid_index = (row//3) * 3 + (col//3)
                if number in rows[row] or number in columns[col] or number in grid[grid_index]:
                    return False
                else:
                    rows[row].add(number)
                    columns[col].add(number)
                    grid[grid_index].add(number)
        
        return True
        
                

        