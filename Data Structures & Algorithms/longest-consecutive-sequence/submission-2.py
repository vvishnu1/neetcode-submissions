class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums_set = set(nums)
        longest = 0

        for n in nums_set:
            if n - 1 not in nums_set:
                next_num = n + 1
                maybe_longest = 1
                while next_num in nums_set:
                    next_num += 1
                    maybe_longest += 1
            
                longest = max(longest, maybe_longest)

        return longest
        
        

        