class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # the idea is we can use sorted property of the array and solve with binary serach
        # the idea is we need to find fist where is our pivot
        # then we check that the target value is between pivot or not pivot
        
        l,r = 0, len(nums)-1

        while l <= r:
            m = (l+r)//2
            if nums[m] == target:
                return m
            # for pivot compare we can just use l pointer as refernce
            if nums[l] <= nums[m]:
                # then chekc where our target is line on
                # if yes shift right, if not shift left
                if nums[l] <= target < nums[m]:
                    r = m-1
                else:
                    l = l+1
            # same concept but we just use oppiste condition
            else:
                if nums[m] < target <= nums[r]:
                    l = m+1
                else:
                    r = m-1
        
        return -1