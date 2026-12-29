class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Input: string array
        # Output: array of string arrays
        # 1) Find the letter counts of each letter
        # 2) If a word has the same letter count tuple, append to a list 
        # within a dictionary
        # 3) return list(dict.values())
        ana_dict = defaultdict(list)

        for s in strs:
            count = [0]*26
            for c in s:
                count[ord(c) - ord('a')] += 1
            ana_dict[tuple(count)].append(s)
        return list(ana_dict.values())


