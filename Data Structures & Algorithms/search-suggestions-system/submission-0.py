class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        products.sort()
        res = []
        l, r = 0, len(products) - 1
        c = ""
        for i, ch in enumerate(searchWord):
            c += searchWord[i]
            while l <= r and (len(products[l]) <= i or products[l][i] != ch):
                l += 1
            while l <= r and (len(products[r]) <= i or products[r][i] != ch):
                r -= 1
            
            remain = r - l + 1
            suggestion = []
            for j in range(min(3, remain)):
                suggestion.append(products[j + l])
            
            res.append(suggestion)
        
        return res

        

        

        
