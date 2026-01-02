def removeDuplicates(nums: List[int]) -> int:
    dict = {}
    for num in nums:
        if num in dict:
            dict[num] = dict.get(num) + 1
        else:
            dict[num] = 1
    
    i = 0
    
    for num in dict:
        nums[i] = num
        i += 1
        if(dict.get(num) >= 2):
            nums[i] = num
            i += 1
    return i

    
    
nums = [1,1,1,2,2,3]
print(removeDuplicates(nums))
