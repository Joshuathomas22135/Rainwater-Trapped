""" A Python program that calculates how much water is trapped between bars by comparing the tallest bars on the 
left and right with the height of the gap between them."""

def trap(height):
    if not height:
        return 0
    left , right =0 ,len(height)-1
    leftMax, rightMax=height[left], height[right]
    water=0
    while left<right:
        if leftMax<rightMax:
            left+=1
            leftMax=max(leftMax,height[left])
            water+=leftMax-height[left]
        else:
            right -= 1
            rightMax=max(rightMax,height[right])
            water+=rightMax-height[right]
    return water
print(trap([0,1,0,2,1,0,1,3,2,1,2,1]))

