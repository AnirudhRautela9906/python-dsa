arr: list = [13434, 22, 43, 12, 54, 123, 5, 34, 2313]
target = 22
# One manual search
for i in range(len(arr)):
    if arr[i] == target:
        print("Index:", i)
        break

# Time complexity: O(n) worst/average case, O(1) best case
# Space complexity: O(1)
