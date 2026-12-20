def count_smaller(nums):
    n = len(nums)
    result = []
    for i in range(n):
        count = 0
        for j in range(i + 1, n):
            if nums[j] < nums[i]:
                count += 1
        result.append(count)
    return result
 nums=list(map(int,input().split()))
print(count_smaller(nums))