class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        nums1.extend(nums2)
        nums1.sort()
        x=len(nums1)
        mid=x//2
        
        if x % 2 == 0:
            median = (nums1[mid - 1] + nums1[mid]) / 2.0
        else:
            median = nums1[mid]
        return median
nums1=list(map(int,input().split()))
nums2=list(map(int,input().split()))

sol = Solution()
output = sol.findMedianSortedArrays(nums1,nums2)

print(output)

        