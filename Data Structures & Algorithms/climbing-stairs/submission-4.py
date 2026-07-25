class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 0:
            return 1
        elif n == 1:
            return 1 
        
        arr = [0] * (n+1) #due to index 
        arr[0] = 1
        arr[1] = 1

        for i in range(2, n+1): # n+1 is not inclusive 
            arr[i] = arr[i-1] + arr[i-2]
        print(arr)
        return arr[n] 


        