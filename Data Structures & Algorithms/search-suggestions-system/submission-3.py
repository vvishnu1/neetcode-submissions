class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        products.sort()
        res = []
        pre = ""
        for ch in searchWord:
            pre += ch
            lo = 0
            hi = len(products) - 1
            ans = len(products)
            while lo <= hi:
                mid = (lo + hi) // 2
                if products[mid] >= pre:
                    ans = mid
                    hi = mid - 1
                else:
                    lo = mid + 1
            
            suggestions = []
            for word in products[ans: ans + 3]:
                if word.startswith(pre):
                    suggestions.append(word)
                else:
                    break
            
            res.append(suggestions)
        
        return res





        
