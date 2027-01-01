class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        products.sort()
        l, r = 0, len(products) - 1
        res = []
        for i, ch in enumerate(searchWord):
            while l <= r and (len(products[l]) <= i or products[l][i] != ch):
                l += 1
            while l <= r and (len(products[r]) <= i or products[r][i] != ch):
                r -= 1
            
            window = r - l + 1
            suggestions = []
            for j in range(min(window, 3)):
                suggestions.append(products[l + j])
            
            res.append(suggestions)
        
        return res

            

        

        

        

        
