def solve(P,k,n):
    sumEnergy = sum(P)
    left = 0
    right = (10**5) +1
    #right = max(P)
    while right - left > 0.000001:
        mid = (left + right) / 2
        sumTransfer = 0
        for x in P:
            if x > mid:
                sumTransfer += x - mid
        if mid * n < sumEnergy - sumTransfer * k / 100:
            left = mid
        else:
            right = mid

    print('%.4f' % left)

solve([4,2,1,100],50,4)






'''def solve(arr,n,k):
    sumEnergy = sum(arr)
    start = 0
    end = max(arr)
    while(end-start > 0.000001):
        mid = (end+start)/2
        energyTransfered = 0
        for i in arr:
            if i > mid:
                energyTransfered += (i-mid)
        if n*mid < sumEnergy - energyTransfered*k/100:
            start = mid
        else:
            end = mid
    print(start)
'''


'''def largest_rectange(arr1,arr2,m,n):
    start = 0
    end = 0
    arr1.sort()
    arr2.sort()
    i = 0
    j = 0
    while(i<m and j<n):
        if arr1[i] == arr2[j]:
            if start == 0:
                start = arr1[i]
            else:
                end = arr1[i]
            i+=1
            j+=1
        elif(arr1[i] > arr1[j]):
            j+=1
        else:
            i+=1
    print(end-start)


largest_rectange([1,3,4],[1,2,4],3,3)'''





int solve(int arr[] ,int n ,int k)
{

}














