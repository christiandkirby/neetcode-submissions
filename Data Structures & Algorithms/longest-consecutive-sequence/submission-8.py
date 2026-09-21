class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest  = 0
        numSet = set(nums)

        for num in nums:
            cur_max = 1
            cur_num = num
            if cur_num - 1 in numSet:
                continue
            else:
                while cur_num + 1 in numSet:
                    cur_max += 1
                    cur_num = cur_num + 1
            longest = max(longest, cur_max)
        return longest
