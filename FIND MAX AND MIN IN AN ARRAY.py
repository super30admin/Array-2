#FIND MAX AND MIN IN AN ARRAY 
#Regular approach is to assign inf and -inf to min and max respectively and compare with each ele in array -> this leads to 2n comparisions, TC - O(2n) => O(n)

#Pairwise Min-Max Trick
#Here, we divide up the array into pairs (ele0,ele1) is pair, then (ele2,ele3) and so on...
#Then, check which is smaller and bigger in (ele0,ele1) and assign min and max.
#Then, from next pairs onwards -> check which is bigger and smaller(1st comparison), 
# and then compare max with bigger ele(2nd comparison) and compare min with smaller ele(3rd comparison)

#Even has n/2 pairs -> 3n/2 comparisons, TC - O(3n/2) => O(n)
#Odd has (n-1)/2 paris and 1 extra ele-> 3(n-1)/2 and 2 (cause for last ele you need to check with min and max) => 3(n-1)/2+2 => (3n-1+4)/2 => 
# (3n+1)/2 comparisons=> O(n)


def min_max(arr):
    n=len(arr)

    if n%2==0:
        minele,maxele=(arr[0],arr[1]) if arr[0]<arr[1] else (arr[1],arr[0])
        start=2
    else:
        minele=maxele=arr[0]
        start=1


    for i in range(start,n-1,2):
        a,b=arr[i],arr[i+1]

        if a<b:
            minele=min(minele,a)
            maxele=max(maxele,b)
        else:
            minele=min(minele,b)
            maxele=max(maxele,a)
    return minele,maxele