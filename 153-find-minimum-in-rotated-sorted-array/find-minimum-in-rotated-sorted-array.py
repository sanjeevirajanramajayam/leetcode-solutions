class Solution:
    def findMin(self, arr: list[int]) -> int:
        low = 0 
        high = len(arr) - 1
        mini = float('inf')
        while low <= high:
            mid = (low + high) // 2
            print(low, mid, high)
            if arr[low] <= arr[mid]:
                mini = min(mini, arr[low])
                low = mid + 1
            elif arr[mid] <= arr[high]:
                mini = min(mini, arr[mid])
                high = mid - 1
        return mini