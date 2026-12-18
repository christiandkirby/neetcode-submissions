from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_dict = defaultdict(list)

        for s in strs:
            c_array = [0]*26
            for c in s:
                c_array[ord(c) - ord("a")] += 1
            
            anagram_dict[tuple(c_array)].append(s)
        
        return list(anagram_dict.values())

        