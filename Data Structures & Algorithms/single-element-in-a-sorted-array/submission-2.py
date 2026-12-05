class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        # binary search: sorted, O(logn)
        # every pair starts at even and ends at odd index
        # if a single element appears -> shifts the whole array to pair [odd,even]
        # use binary search to find the range

        l, r = 0, len(nums)-1

        while l<r:
            mid = (l+r)//2
            if mid % 2 != 0:
                mid -= 1
            if nums[mid] == nums[mid+1]:
                l=mid+2
            else:
                r=mid


        return nums[l]