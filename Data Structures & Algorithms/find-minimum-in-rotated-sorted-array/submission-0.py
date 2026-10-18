class Solution:
    def findMin(self, nums: List[int]) -> int:
        # Array not rotated
        if nums[0] <= nums[-1]:
            return nums[0]

        # Array rotated
        start = 0
        end = len(nums)

        i = (start + end) // 2

        while start < end:
            
            if nums[i] > nums[-1]:  # Go forward in array
                start = i
                i = (start + end) // 2
            
            else:
                if nums[i - 1] > nums[i]:  # Reached min
                    return nums[i]
                
                # Go backward in array
                end = i
                i = (start + end) // 2

        return nums[start]