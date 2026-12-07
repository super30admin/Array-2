"""
Given an array of numbers of length N, find both the minimum and maximum. Follow up : Can you do it using less than 2 * (N - 2) comparison

Brute force solution would be 

Have a max assigned to -infinity and min assigned to infinity
iterate over the input array and compare each element with max and min
so Time complexity will be O(n)
no.of comparisions would be 2n, since for eachelement we are doing 2 comparisions for max and min
for n elements we will do 2n comparisions.

optimization in terms of comaprision would be to compare in paires, i.e.,
first compare nums[i] and nums[i+1] if nums[i] is greater then compare max with nums[i] and compare min with nums[i+1] since nums[i] cannnot be min anymore.
this way our timecomplexity would reduce to O(n/2)
and no. of comparisions would reduce to O(3n/2) since for every element we are doing 3 comparisions.
"""

class Solution:
    def minAndMax(self, nums):
        n = len(nums)
        maximum= -float('infinity')
        minimum = float('infinity')
        for i in range(0, n - 1):
            if nums[i] > nums[i + 1]:
                maximum = max(maximum, nums[i])
                minimum = min(minimum, nums[i+1])
            else:
                maximum = max(maximum, nums[i+1])
                minimum = min(minimum, nums[i])
        return [maximum, minimum]

if __name__ == '__main__':
    obj = Solution()
    print(obj.minAndMax([1,2,3,-8,4,5,6,7]))
