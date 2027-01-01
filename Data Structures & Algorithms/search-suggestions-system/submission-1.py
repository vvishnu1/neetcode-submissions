class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        products.sort()
        res = []
        l, r = 0, len(products) - 1
        for i, ch in enumerate(searchWord):
            
            while l <= r and (len(products[l]) <= i  or products[l][i] != ch):
                l += 1
            while l <= r and (len(products[r]) <= i  or products[r][i] != ch):
                r -= 1
            
            suggestions = []
            remain = r - l + 1
            for j in range(min(3, remain)):
                suggestions.append(products[l + j])
            
            res.append(suggestions)
        
        return res

        

        

        

        
