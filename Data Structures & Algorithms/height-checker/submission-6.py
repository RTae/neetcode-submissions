class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        # Idea : do a sort and then we do a comparision

        # Sort first
        count = [0]*101
        for h in heights:
            count[h]+=1
        
        expected = []
        for h in range(1,101):
            c = count[h]

            for _ in range(c):
                expected.append(h)
        
        # Then compare it
        res = 0
        for i in range(len(heights)):
            if heights[i] != expected[i]:
                res+=1

        return res