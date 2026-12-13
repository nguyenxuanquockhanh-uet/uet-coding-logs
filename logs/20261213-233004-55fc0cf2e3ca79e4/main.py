def sum_local_maxima(arr):
    total = 0
       for i in range(1, len(arr) - 1):
        if arr[i] > arr[i - 1] and arr[i] > arr[i + 1]:
            total += arr[i]
    return total
print(sum_local_maxima(nums))