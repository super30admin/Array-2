// Time Complexity: O(N)
// Space Complexity: O(1)

class Solution {
    public int[] findMinMax(int[] nums) {
        int min = nums[0];
        int max = nums[0];
        int i = 1;

        if (nums.length % 2 == 0) {
            if (nums[0] < nums[1]) {
                max = nums[1];
            } else {
                min = nums[1];
            }
            i = 2;
        }

        for (; i < nums.length; i += 2) {
            int smaller = nums[i];
            int larger = nums[i + 1];

            if (smaller > larger) {
                smaller = nums[i + 1];
                larger = nums[i];
            }

            if (smaller < min) {
                min = smaller;
            }
            if (larger > max) {
                max = larger;
            }
        }

        return new int[] {min, max};
    }
}