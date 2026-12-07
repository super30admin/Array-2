#Problem 2
# We compare the first one or two elements to initialize the min and max.
# Then we scan the array in pairs and update min and max by comparing within the pair first.
#This reduces the number of comparisons to about 1.5 * n, making it efficient.

#T: O(n)
#S: O(1)

class Solution:
    def getMinMax(self, arr):
        n = len(arr)
        i = 0
        
        if n % 2 == 0:
            if arr[i] < arr[i+1]:
                min_val = arr[i]
                max_val = arr[i+1]
                
            else:
                min_val = arr[i+1]
                max_val = arr[i] 
                
        else:
            min_val = max_val = arr[i]
            i = 1
            
        while i < n-1:
            if arr[i] < arr[i+1]:
                min_val = min(min_val, arr[i])
                max_val = max(max_val, arr[i+1])
                
            else:
                min_val = min(min_val, arr[i+1])
                max_val = max(max_val, arr[i])
                
            i += 2
                
        return [min_val, max_val]