def candy(ratings: List[int]) -> int:
    n = len(ratings)

    left = [1]*n

    for i in range(1, n):
        if ratings[i - 1] < ratings[i]:
            left[i] = (left[i-1] + 1)
    
    sum = 1
    prev_val = 1
    for i in range(n - 2, -1, -1):
        if(ratings[i] > ratings[i + 1]):
            prev_val += 1
        else:
            prev_val = 1
        sum += max(left[i], prev_val)
    return sum



nums = [1,2,87,87,87,2,1]
print(candy(nums))    


from typing import List

class Solution:
    def candy(self, ratings: List[int]) -> int:
        n = len(ratings)
        if n == 0:
            return 0
        if n == 1:
            return 1

        candies = 1      # first child gets at least 1
        up = 0           # length of current increasing run
        down = 0         # length of current decreasing run
        peak = 0         # length of last increasing run (peak height)

        for i in range(1, n):
            if ratings[i] > ratings[i - 1]:
                # start or continue an ascending run
                up += 1
                peak = up
                down = 0
                candies += 1 + up  # child gets 1 plus run length
            elif ratings[i] < ratings[i - 1]:
                # descending run
                up = 0
                down += 1
                candies += 1 + down - (1 if down <= peak else 0)
                # Explanation:
                # In descent, each step adds 'down' candies (1 for current + compensation),
                # but if down <= peak, the peak was not yet higher than both neighbors,
                # so we subtract 1 to avoid double counting; equivalently,
                # when down == peak, give one more to the peak (handled by this formula).
            else:
                # equal ratings -> reset runs; current child gets 1
                up = 0
                down = 0
                peak = 0
                candies += 1

       


    