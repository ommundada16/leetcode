class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        seen = [[],[]]

        nums1 = set(nums1)
        nums2 = set(nums2)

        
        for num in nums1:
            if num not in nums2:
                seen[0].append(num)
      
        for num in nums2:
            if num not in nums1:
                seen[1].append(num)

        return seen
