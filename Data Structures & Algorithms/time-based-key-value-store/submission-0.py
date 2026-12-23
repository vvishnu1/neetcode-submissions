from collections import defaultdict
class TimeMap:
    def __init__(self):
        hashMap = defaultdict(list)
        self.hashMap = hashMap


    def set(self, key: str, value: str, timestamp: int) -> None:
        hashMap = self.hashMap
        hashMap[key].append((value, timestamp))
        

    def get(self, key: str, timestamp: int) -> str:
        hashMap = self.hashMap
        List_1 = hashMap[key]
        lo = 0
        hi = len(List_1) - 1
        res = ""
        while lo <= hi:
            mid = (lo + hi) // 2
            nums_mid = List_1[mid][1]
            if timestamp > nums_mid:
                res = List_1[mid][0]
                lo = mid + 1
            elif timestamp < nums_mid:
                hi = mid - 1
            else:
                return List_1[mid][0]

            
        
        return res
        
