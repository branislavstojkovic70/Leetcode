class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        sortMerged = sorted(nums1 + nums2)
        if len(sortMerged) % 2 == 0: 
            return (sortMerged[len(sortMerged) // 2] + sortMerged[len(sortMerged) // 2 - 1]) / 2
        else: 
            return sortMerged[len(sortMerged) // 2]

