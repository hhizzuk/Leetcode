class Solution(object):
    def findPeakElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
    
        left = 0
        right = len(nums) - 1
        while (left < right):
            mid = (left + right) // 2

            if (nums[mid] > nums[mid - 1] and nums[mid] > nums[mid + 1]):
                return mid
            elif nums[mid] > nums[mid + 1]:
                right = mid
            else:
                left = mid + 1

        
        return left
    def bruteforce_findPeakElement(self, nums: list[int]) -> int:
        n = len(nums)

        for i in range(n):
            if i > 0:
                left = nums[i - 1]
            else:
                left = float('-inf')
            if i < n - 1:
                right = nums[i + 1]
            else:
                right = float('-inf')
        
            if nums[i] > left and nums[i] > right:
                return i