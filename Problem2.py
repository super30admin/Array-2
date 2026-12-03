# Time Complexity : O(n)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. We take initial mini and maxi value based on the length of the array.
#          2. Then we iterate and compare in pairs to avoid doing 2 * (N-2) comparisions.
#          3. We comapre the pair in the array against each other and then compare the smaller of these against the mini and larger against maxi and update if found.

def getMinMax(arr):
    n = len(arr)

    if n % 2:
        mini = maxi = arr[0]
        i = 1
    else:
        mini = min(arr[0], arr[1])
        maxi = max(arr[0], arr[1])
        i = 2

    while i < n - 1:
        if arr[i] < arr[i+1]:
            mini = min(mini, arr[i])
            maxi = max(maxi, arr[i + 1])
        else:
            mini = min(mini, arr[i + 1])
            maxi = max(maxi, arr[i])
        i += 2
    return [mini, maxi]


if __name__ == "__main__":
    arr = [3, 5, 4, 1, 9]

    result = getMinMax(arr)

    print(result[0], result[1])