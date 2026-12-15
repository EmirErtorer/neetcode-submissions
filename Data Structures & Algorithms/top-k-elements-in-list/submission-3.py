class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # a dict where key: number, value: occurence
        frequency = dict()

        for num in nums:
            if num not in frequency:
                frequency[num] = 1
            else:
                frequency[num] += 1

        
        return sorted(frequency, key = frequency.get, reverse=True)[:k]