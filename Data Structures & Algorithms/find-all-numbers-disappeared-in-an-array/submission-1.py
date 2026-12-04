class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        # Using a hash set create a number from 1 to len(nums)
        # then we loop over hash and then discrad that number from has
        # if there is a number left it's a missing number
        
        n = len(nums)
        store = set(range(1,n+1))

        for num in nums:
            store.discard(num)
        
        return list(store)