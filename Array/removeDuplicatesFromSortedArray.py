def removeDuplicates(nums: List[int]) -> int:
    s = set(nums)
    j = 0
    for i in s:
        nums[j] = i
        j += 1
    temp_arr = nums[:len(s)]
    temp_arr.sort()
    nums[:len(s)] = temp_arr
    return len(s)



nums = [-1,0,0,0,0,3,3]
print(removeDuplicates(nums))

