class Solution:
    def countCompleteDayPairs(self, arr: List[int]) -> int:
        c = 0
        n = len(arr)
        for i in range(n):
            for j in range(i+1,n):
                if (arr[i]+arr[j])%24 ==0:
                    c+=1
                    print(arr[i],arr[j])
        
        return c