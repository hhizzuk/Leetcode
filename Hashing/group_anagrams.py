class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dictionary = defaultdict(list)
        for i in strs:
            temp = "".join(sorted(i))
            dictionary[temp].append(i)
        
        return list(dictionary.values())
    def bruteforce_groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = []
        for word in strs:
            placed = False

            for group in groups:
                if sorted(word) == sorted(group[0]):
                    groups.append(word)
                    placed = True
                    break
            if not placed:
                groups.append([word])