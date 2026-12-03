# Time Complexity : O(m * n)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. For each num in nums, each num should be at num - 1 index.
#          2. Go to that index and multiply by -1 to identify the numbers left positive in the second scan of the given array.
#          3. In the second scan, the missing number indexes will be left positive so we append index + 1 into the res array.


class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:

        res = []
        for i, num in enumerate(nums):
            nums[abs(num) - 1] = -abs((nums[abs(num) - 1]))
        
        for i, num in enumerate(nums):
            if num < 0:
                nums[i] = -(nums[i])
            else:
                res.append(i+1)
        return res