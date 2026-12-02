import java.util.*;
class Problem1 {
    public List<Integer> findDisappearedNumbers(int[] nums) {
        
        int n = nums.length;
        List<Integer> result = new ArrayList<>();

        for(int i =0;i<n;i++){
            int index = Math.abs(nums[i]) - 1;
            if(nums[index] >= 1){
            nums[index] = nums[index] * -1;
            }
        }
        for(int i = 0;i<n;i++){
            if(nums[i] >= 1){
                result.add(i + 1);
            }
        }
        return result;

    }

    public static void main(String[] args) {
    Problem1 obj = new Problem1();
    int[] nums = {4,3,2,7,8,2,3,1};
    System.out.println(obj.findDisappearedNumbers(nums));
    }
}

//Time complexity : 0(n) + O(n) = O(n)
//Space complexity : O(1) ==>These type of problems are known as temperory state change patterns.