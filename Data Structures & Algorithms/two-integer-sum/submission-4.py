class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = list()
        list_len = len(nums)
        # set of numbers in the list
        running_set = dict()

        for i in range(list_len):
            tar = target - nums[i]
            if tar not in running_set:
                running_set[nums[i]] = i
            else:
                index = running_set[tar]
                # sum found
                result.append(index)
                result.append(i)
                
                break
                
        return result