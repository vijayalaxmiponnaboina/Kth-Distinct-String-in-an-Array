class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq={}
        ans=[]
        for s in arr:
            freq[s]=freq.get(s,0)+1
        for v in freq:
            if freq[v]==1:
                ans.append(v)
        if len(ans)>=k:
            return ans[k-1]
        return ""