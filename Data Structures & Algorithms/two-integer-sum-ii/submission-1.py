class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        sum = 0
        i, j = 0, len(numbers) - 1
        res = []

        while i < j:
            sum = numbers[i] + numbers[j]

            if numbers[i] + numbers[j] > target:
                j -= 1

            if numbers[i] + numbers[j] < target:
                i += 1

            if numbers[i] + numbers[j] == target:
                res.append(i + 1)
                res.append(j + 1)
                break
        
        
        return res

        




        