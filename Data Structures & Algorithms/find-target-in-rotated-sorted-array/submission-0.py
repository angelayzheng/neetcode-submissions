class Solution:
    def search(self, nums: List[int], target: int) -> int:
        return search_helper(nums, target, 0, len(nums))
        

def search_helper(nums: List[int], target: int, begin: int, end: int) -> int:

    if nums[begin] == target:
        return begin

    if nums[end - 1] == target:
        return end - 1

    if end - begin <= 1:
        return -1

    if nums[begin] < nums[end - 1] and (target < nums[begin] or target > nums[end - 1]):
        return -1

    m = (begin + end) // 2

    if nums[m] == target:
        return m

    if nums[begin] < target < nums[end - 1]:
        if target < nums[m]:
            return search_helper(nums, target, begin, m)
        else:
            return search_helper(nums, target, m, end)

    else:
        return max(search_helper(nums, target, begin, m), search_helper(nums, target, m, end))
