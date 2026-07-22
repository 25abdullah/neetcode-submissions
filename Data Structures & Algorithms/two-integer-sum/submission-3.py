class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        add_list = []
        mapping = {}
        for i in range(len(nums)):
            if target - nums[i] in mapping.keys():
                if i < mapping.get(target - nums[i]):
                    add_list.append(i)
                    add_list.append(mapping.get(target - nums[i]))
                else:
                    add_list.append(mapping.get(target - nums[i]))
                    add_list.append(i)


            else:
                mapping[nums[i]] = i
        return add_list
            
        