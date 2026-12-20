import bisect
def maxSubarraySumModulo(nums, m):
    max_sum = 0
    prefix = 0
    sorted_prefixes = [0] 
    for num in nums:
        prefix = ((prefix + num) % m + m) % m

        max_sum = max(max_sum, prefix)

        idx = bisect.bisect_right(sorted_prefixes, prefix)
        if idx < len(sorted_prefixes):
            max_sum = max(max_sum, prefix - sorted_prefixes[idx] + m)

        bisect.insort(sorted_prefixes, prefix)

    return max_sum
import ast
nums = ast.literal_eval(input().strip())
m = int(input().strip())
print(maxSubarraySumModulo(nums, m))