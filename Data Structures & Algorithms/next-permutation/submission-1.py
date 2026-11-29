class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # find right most index where nums[index] < nums[index+1] (after this nums is non-increasing)
        # [1,2,3,4]
        n=len(nums)
        pivot = n-2
        while pivot >= 0 and nums[pivot] >= nums[pivot+1]:
            pivot -= 1
        
        # find swap index (rightmost in nums where nums[swap] > nums[pivot])
        if pivot>=0:
            swap = n-1
            while nums[swap] <= nums[pivot]:
                swap-=1
            nums[swap], nums[pivot] = nums[pivot], nums[swap]
        
        # reverse suffix to get next smallest lexicographically greater permutation
        left, right = pivot+1, n-1
        while left<right:
            nums[left], nums[right] = nums[right], nums[left]
            left+=1
            right-=1

        


        