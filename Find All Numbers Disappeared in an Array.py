#Problem 1
# We use each number in the array to mark its corresponding index negative.
# If any index remains positive, it means that number was missing from the array.
# So we collect all those index+1 values as the result.

#T: O(n)
#S: O(1)


class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        for num in nums:
            idx = abs(num) - 1
            if nums[idx] > 0:
                nums[idx] = -nums[idx]

        res = []
        for i, val in enumerate(nums):
            if val > 0:
                res.append(i+1)

        return res