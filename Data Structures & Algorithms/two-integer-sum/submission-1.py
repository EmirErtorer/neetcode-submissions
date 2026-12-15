class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = list()
        list_len = len(nums)
        # set of numbers in the list
        running_set = dict()

        for i in range(list_len):
            tar = target - nums[i]
            if tar not in running_set.values():
                running_set[i] = nums[i]
            else:
                index = next((key for key, val in running_set.items() if val == tar), None)

                # sum found
                result.append(i)
                result.append(index)
                break
                
        return sorted(result)