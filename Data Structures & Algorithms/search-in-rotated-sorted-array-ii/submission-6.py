class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        
        l, r = 0, len(nums)-1

        while l<=r:

            m=(l+r)//2

            if nums[m]==target:
                return True
            
            # there is a case where l, r, and m are all equal which we dont know where to shift
            # so we add a logic to shift both side for this case
            # ex. [1,0,1,1,1]
            if nums[l] == nums[m] == nums[r]:
                l += 1
                r -= 1
            elif nums[l] <= nums[m]:
                if nums[l] <= target < nums[m]:
                    r = m-1
                else:
                    l = m+1
            else:
                if nums[m] < target <= nums[r]:
                    l = m+1
                else:
                    r = m-1
            
        return False