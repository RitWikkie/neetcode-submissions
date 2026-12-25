class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqlis=[[] for i in range(len(nums)+1)]
        count_nums={}
        for i in nums:
            count_nums[i]=1+count_nums.get(i,0)
        for n,c in count_nums.items():
            freqlis[c].append(n)

        res=[]
        for i in range(len(freqlis)-1,0,-1):
            for n in freqlis[i]:
                res.append(n)
                if len(res)==k:
                    return res


            





        