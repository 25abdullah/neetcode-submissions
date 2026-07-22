class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        add_list = []
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    add_list.append(i)
                    add_list.append(j)
                    return add_list
            
        