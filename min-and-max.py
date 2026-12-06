class Solution:
    def getMinMax(self, arr):
        # code here
        #the logic is to compare it in pairs to reduce the number of comparisons
        #if odd number of elemens in array both min and max assigned to the firs elenemt
        # else firts elemen t ad min and then next and max and the start comparision in paris
        n=len(arr)
        if (n%2==1):
            #aray is odd number
            minn=maxx=arr[0]
            i=1
        else:
            if arr[0]<arr[1]:
                minn=arr[0]
                maxx=arr[1]
            else:
                minn=arr[1]
                maxx=arr[0]
            i=2
        while i<n-1:
            if arr[i]<arr[i+1]:
                minn=min(minn,arr[i])
                maxx=max(maxx,arr[i+1])
            else:
                minn=min(minn,arr[i+1])
                maxx=max(maxx,arr[i])
            i+=2
        return [minn,maxx]
            