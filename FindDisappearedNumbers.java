// Time Complexity : O(N)
// Space Complexity : O(1)

class Solution {
    public List<Integer> findDisappearedNumbers(int[] nums) {
        int n = nums.length;
        List<Integer> list = new ArrayList<>();

        for(int i = 0; i < n; i++){
            int index = Math.abs(nums[i]) - 1;
            if(nums[index] > 0){
                //make it -ve
                nums[index] = nums[index] * -1;
            }
        }
        //Look for all the +ve numbers if +ve add to result
        for(int i = 0; i < n; i++){
            if(nums[i] > 0){
                list.add(i+1);
            }else{
                nums[i] = nums[i] * -1;
            }
        }
        return list;
    }
}