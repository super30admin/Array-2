/**
 * @param {number[]} nums
 * @return {number[]}
 */
var findDisappearedNumbers = function(nums) {
    // [4,3,2,7,2,8,3,1]
    for(let i =0;i<nums.length;i++) {
        let numAtIndex = Math.abs(nums[i]);
        if(nums[numAtIndex-1] > 0) {
            // means this correspinding index is already available, so mark neg
            nums[numAtIndex-1] *= -1        
        }
    }

    let outputArr = [];
    for(let i =0;i<nums.length;i++) {
        // check the positive numbers
        if(nums[i] > 0) {
            // this index + 1 is not present in the nums
            outputArr.push( i + 1)
        }
    }
   return outputArr;
};