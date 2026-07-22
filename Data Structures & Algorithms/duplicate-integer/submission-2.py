class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s = set()
        for elem in nums:
            if elem not in s:
                s.add(elem)
            else:
                return True 
        return False  
            