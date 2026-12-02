import java.util.*;

class Problem2 {
    public ArrayList<Integer> getMinMax(int[] arr) {
        ArrayList<Integer> result = new ArrayList<>();
        int n = arr.length;
        
        int min = arr[0];
        int max = arr[0];
        
        for(int i =0;i<n;i++){
            
            if(arr[i] > max){
                max = arr[i];
            }
            else if(arr[i]<min){
                min = arr[i];
            }
        }
        result.add(min);
        result.add(max);
        return result;
    }
    public static void main(String[] args) {
    Problem2 obj = new Problem2();
    int[] nums = {4,10,2,7,8,9,3,1};
    System.out.println(obj. getMinMax(nums));
    }
}
//Time Complexity : O(n)
//Space Complexity : O(1)
