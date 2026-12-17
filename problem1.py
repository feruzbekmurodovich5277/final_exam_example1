
def search_insert_position(nums: list[int], target: int)->int:
    if target in nums:
        return nums.index(target)
    else: 
        nums.append(target)
        nums = sorted(nums)
        return nums.index(target)

    
