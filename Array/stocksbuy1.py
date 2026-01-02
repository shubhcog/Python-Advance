import math
def maxProfit(prices: List[int]) -> int:
    minElement, maxprofit = math.inf, 0
    for num in nums:
        maxprofit = max(num - minElement, maxprofit)
        minElement = min(minElement, num)
    return maxprofit

nums = [7,1,5,3,6,4]
print(maxProfit(nums))
