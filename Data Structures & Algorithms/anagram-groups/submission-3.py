from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        array_to_str = defaultdict(list)
        for str in strs:
            counts = [0] * 128
            for char in str:
                counts[ord(char) - ord("a")] += 1
            
            array_to_str[tuple(counts)].append(str)
        
        return list(array_to_str.values())
        
        return res


        
            




        

        

            
        

        



