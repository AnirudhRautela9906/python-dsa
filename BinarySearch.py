arr: list = [11, 22, 33, 44, 55, 66, 77, 88, 99]
target = 44
left = 0
right = len(arr) - 1

while left <= right:
    mid = int((left + right) / 2)
    if arr[mid] == target:
        print("Index:", mid)
        break
    elif arr[mid] > target:
        right = mid - 1
    else:
        left = mid + 1
else:
    print("Target not found")

# Time complexity: O(log n) worst/average case, O(1) best case
# Space complexity: O(1)
