from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count=Counter(arr)
        dis=[s for s in arr if count[s]==1]
        return dis[k-1] if len(dis)>=k else ""