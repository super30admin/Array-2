class Solution:
    def findMinMax(self, nums):
        # I compare the first two numbers to decide the initial minimum and maximum.
        # Then I take two numbers at a time and first compare them with each other.
        # I check the smaller one against the minimum and the larger one against the maximum.

        n = len(nums)

        if n == 1:
            return nums[0], nums[0]

        if nums[0] < nums[1]:
            minimum = nums[0]
            maximum = nums[1]
        else:
            minimum = nums[1]
            maximum = nums[0]

        i = 2

        while i < n - 1:
            if nums[i] < nums[i + 1]:
                smaller = nums[i]
                larger = nums[i + 1]
            else:
                smaller = nums[i + 1]
                larger = nums[i]

            minimum = min(minimum, smaller)
            maximum = max(maximum, larger)

            i += 2

        if i < n:
            minimum = min(minimum, nums[i])
            maximum = max(maximum, nums[i])

        return minimum, maximum


# Time Complexity: O(n) - Each element is checked once.
# Space Complexity: O(1) - Only a few variables are used.
# Comparisons: Approximately 3n/2, which is less than 2 * (n - 2) for sufficiently large n.