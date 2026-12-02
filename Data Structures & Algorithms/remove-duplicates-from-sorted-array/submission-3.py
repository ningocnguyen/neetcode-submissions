class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l=0
        n=len(nums)
        for right in range(1, n):
            if nums[right] != nums[right-1]:
                l+=1
                nums[l] = nums[right]
                
        
        return l+1