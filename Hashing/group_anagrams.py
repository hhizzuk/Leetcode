class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dictionary = defaultdict(list)
        for i in strs:
            temp = "".join(sorted(i))
            dictionary[temp].append(i)
        
        return list(dictionary.values())
