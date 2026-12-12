class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        n1 = len(s)
        n2 = len(t)

        if n1 != n2:
            return False
        
        s_array = [0] * 26
        t_array = [0] * 26

        for i in range(n1):
            s_array[ord(s[i]) - ord("a")] += 1
        
        for i in range(n2):
            t_array[ord(t[i])- ord("a")] += 1
        
        if s_array == t_array:
            return True
        else:
            return False
        



        