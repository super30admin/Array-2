"""
Given an array nums of n integers where nums[i] is in the range [1, n], return an array of all the integers in the range [1, n] that do not appear in nums.

 

Example 1:

Input: nums = [4,3,2,7,8,2,3,1]
Output: [5,6]
Example 2:

Input: nums = [1,1]
Output: [2]


Time complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = []

        for i in nums:
            val = abs(i)
            idx = val - 1
            if nums[idx] > 0:
                temp = nums[idx]
                nums[idx] = -temp

        for i in range(0, n):
            if nums[i] > 0:
                res.append(i+1)

        return res