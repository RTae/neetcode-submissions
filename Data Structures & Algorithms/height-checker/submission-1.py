class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        count = [0] * 101
        for h in heights:
            count[h]+=1
        
        # do a sort first
        exptected = []
        for h in range(1, 101):
            c = count[h]
            for _ in range(c):
                exptected.append(h)
        
        # then do a compare which order is not correct
        res = 0
        for i in range(len(heights)):
            if heights[i] != exptected[i]:
                res += 1
        
        return res