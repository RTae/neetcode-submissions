class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        # [2,3,4,5,1]
        l,r = 0, len(nums)-1

        while l < r:
            # 4
            m = (l+r) // 2
            # 4 > 1
            if nums[m] > nums[r]:
                l = m+1
            else:
                r = m
            
        return nums[l]