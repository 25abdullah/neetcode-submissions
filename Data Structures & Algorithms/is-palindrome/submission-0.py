class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join(filter(str.isalnum, s)).lower()
        start = 0
        end = len(s) - 1
        while start <= end:
            if s[start] != s[end]:
                print(s[start])
                print(s[end])
                return False
            else:
                start +=1 
                end -=1 
        
        return True 



        