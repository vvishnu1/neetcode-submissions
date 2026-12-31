class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        one_ahead = 1
        two_ahead = 0
        curr = 0

        for i in range(n - 1, -1, -1):
            curr = 0
            
            if s[i] in '123456789':
                curr += one_ahead
            

            if i + 1 < n and (s[i] == '1' or (s[i] == '2' and s[i + 1] in '0123456')):
                curr += two_ahead
            
            two_ahead = one_ahead
            one_ahead = curr
        
        return one_ahead