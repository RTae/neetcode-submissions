class Solution:
    def findMin(self, nums: List[int]) -> int:
        # the idea is we can use a binary serach to find a min array by look at where our pior is it lower or upper sorted arry
        # ex. [3,4,5,1,2]

        
        l, r = 0, len(nums) - 1
        while l < r:
            # for example input m is 5
            m = (l+r)//2

            # if we look at where our pivot is on we can see that it's on the center of the array where we can see
            # the pivot is a upper sorted part of a array
            # so we need to shift left, since we want to find a minimum value from a array 
            if nums[m] > nums[r]:
                l = m+1
            # if our pivot is in lower part of the array we need to shift right, since we alreay on it
            else:
                r = m
        # just search until the search range collape so return left pointer 
        return nums[l]