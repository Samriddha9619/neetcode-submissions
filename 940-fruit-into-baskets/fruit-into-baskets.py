class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        dix={}
        l=0
        res=0
        for r in range(len(fruits)):
            if fruits[r] in dix:
                dix[fruits[r]]+=1
            else:
                dix[fruits[r]]=1
            while len(dix)>2:
                dix[fruits[l]]-=1
                if dix[fruits[l]]==0:
                    del dix[fruits[l]]
                l+=1
            if len(dix)<=2:
                res=max(res,r-l+1)
        return res


        