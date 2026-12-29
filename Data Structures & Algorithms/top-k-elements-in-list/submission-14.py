class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Can the input be an empty array? If so, what should I return?
        # Can k be 0?
        # Input: int array: nums; int: k;
        # Output: int array

        # 1) Get the counts of each unique integer in nums
        # 2) group integers by their count in array of arrays and 0's
        # 3) loop backwards through the groups counts array and add all
        # content in an index to the answer array
        # 4) return the answer array when the length matches k

        counts = Counter(nums)

        count_array = [0] * (len(nums)+1)

        for num, count in counts.items():
            if count_array[count] == 0:
                count_array[count] = [num]
            else:
                count_array[count].append(num)
        
        ans = []
        for i in range(len(count_array)-1, -1, -1):
            if count_array[i] != 0:
                ans.extend(count_array[i])
            else: continue

            if len(ans) == k:
                return ans
            