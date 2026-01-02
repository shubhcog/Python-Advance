def removeElement (nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        i = 0

        while(i < len(nums) and nums[i] != val):
            i += 1
        
        j = i + 1
        print("I:", i, " J:", j)
        while(j < len(nums)):
                if(nums[j] != val):
                        temp = nums[i]
                        nums[i] = nums[j]
                        nums[j] = temp
                        j += 1
                        i += 1
                else:
                    j += 1
        return len(nums) - nums.count(val)
        # print(nums.count(val))
        # print(nums)

nums = [0, 1, 2, 2, 3, 0, 4, 2]
# [2,3,2,3]
# [2, ]
val = 2
removeElement(nums, val)

