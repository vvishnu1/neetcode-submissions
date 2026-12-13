class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        t = rows * cols
        l = 0
        r = t - 1

        while l <= r:
            mid = (l + r) // 2
            i = mid // cols
            j = mid % cols
            nums_mid = matrix[i][j]
            if nums_mid == target:
                return True
            elif nums_mid < target:
                l = mid + 1
            else:
                r = mid - 1
        
        return False
