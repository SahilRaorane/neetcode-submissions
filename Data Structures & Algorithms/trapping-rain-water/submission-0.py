class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0 
        right = len(height) - 1
        maxleft,maxright = height[left],height[right]
        total = 0
        while left<right:
            if maxleft<maxright:
                left+=1
                maxleft = max(maxleft,height[left])
                total += maxleft - height[left]
            else:
                right-=1
                maxright = max(maxright,height[right])
                total += maxright - height[right]

        return total