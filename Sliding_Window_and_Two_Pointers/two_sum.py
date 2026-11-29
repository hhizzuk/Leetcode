class Solution(object):
    def twoSum(self, nums, target):
        #sort & 2 ptrs
        pairs = []
        for i in range(len(nums)):
            pairs.append((nums[i], i))

        pairs.sort()
        st = 0
        ed = len(nums) - 1

        while st < ed:
            curr = pairs[st][0] + pairs[ed][0]
            if curr > target:
                ed -= 1
            elif curr < target:
                st += 1
            else:
                return [pairs[st][1], pairs[ed][1]]
        return [-1, -1]

    def dictionary_twoSum(self, nums, target):
        dictionary = {}

        for i in range(len(nums)):
            val = target - nums[i]
            
            if val in dictionary:
                return [i, dictionary[val]]
            else:
                dictionary[nums[i]] = i

        return [-1, -1]