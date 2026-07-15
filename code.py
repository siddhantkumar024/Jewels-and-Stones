class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        d={}
        for sto in stones:
            if sto not in d:
                d[sto]=1
            else:
                d[sto]+=1
        c=0
        for i in jewels:
            if i in d:
                c+=d[i]
        return c

        
