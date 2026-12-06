class Solution:
    def findDisappearedNumbers(self, nums):
        # I go through the array and use each number to mark its corresponding index.
        # I make the number at that index negative so I know it has appeared.
        # After that, I check which positions are still positive and return those missing numbers.

        for num in nums:
            index = abs(num) - 1

            if nums[index] > 0:
                nums[index] = -nums[index]

        result = []

        for i in range(len(nums)):
            if nums[i] > 0:
                result.append(i + 1)

        return result


# Time Complexity: O(n) - We go through the array twice.
# Space Complexity: O(1) - We modify the input array without using extra space.
# (Output array is not counted.)