class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        s=set()
        res=[]
        n=len(nums)
        for i in range(n):
            s.add(nums[i])
        for i in range(1,n+1):
            if i not in s:
                res.append(i)
        return res