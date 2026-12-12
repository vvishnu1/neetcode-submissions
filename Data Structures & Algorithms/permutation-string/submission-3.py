class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1 = len(s1)
        n2 = len(s2)

        if n1 > n2:
            return False
        
        n1_array = [0] * 26
        n2_array = [0] * 26

        for i in range(n1):
            n1_array[ord(s1[i]) - ord("a")] += 1
            n2_array[ord(s2[i]) - ord("a")] += 1
        
        if n1_array == n2_array:
            return True
        
        for i in range(n1, n2):
            n2_array[ord(s2[i]) - ord("a")] += 1
            n2_array[ord(s2[i - n1]) - ord("a")] -= 1
            if n1_array == n2_array:
                return True
            
        return False
        

        
         



                

        