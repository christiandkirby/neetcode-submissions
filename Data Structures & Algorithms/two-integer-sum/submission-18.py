class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Are the inputs sorted?
        # 1) Get the indices of all values in nums
        # 2) loop through nums, checking if the target - current number 
        # is in the dictionary
        # 3) if it does, compare indices and return them in ascending
        # order. Otherwise, go to the next number.
        # Is there a guaranteed answer? If no, what should I output?
        # Are all inputs unique or can duplicates occur?

        num_indices = {}

        for idx, val in enumerate(nums):
            num_indices[val] = idx
        
        for i in range(len(nums)):
            search = target - nums[i]
            if search in num_indices.keys():
                s_idx = num_indices.get(search)
                if i != s_idx:
                    return [i, s_idx] if i < s_idx else [s_idx, i]
                else:
                    continue
