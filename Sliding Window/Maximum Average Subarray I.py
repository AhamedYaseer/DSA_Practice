Problem:
Maximum Average Subarray I (https://leetcode.com/problems/maximum-average-subarray-i/description/)

Approach:
Brute Force / Fixed-Size Subarray Sum

Why this works:
We consider every possible contiguous subarray of size `k`.

For each window:
- Calculate the sum of all elements within the window.
- Divide the sum by `k` to get the average.
- Update `max_avg` if the current average is larger.

We move the window one position to the right and repeat the process until every possible window has been considered.

This ensures that all contiguous subarrays of size `k` are checked and the maximum average is returned.

Time Complexity:
O(n * k)
For each possible window, we calculate its sum by traversing `k` elements. There are approximately `n` windows.

Space Complexity:
O(1)
Only a few variables are used regardless of the input size.

# ----------------------------------
# Brute Force / Fixed-Size Subarray Sum
# ----------------------------------

class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        max_avg=float("-inf")
        l=0
        r=l+k-1
        while r<len(nums):
            list_sum=sum(nums[l:r+1])
            list_avg=list_sum/k
            max_avg=max(max_avg,list_avg)
            l+=1
            r+=1
        return max_avg

Approach:
Fixed-Size Sliding Window / Running Window Sum

Why this works:
Instead of recalculating the sum of every window from scratch, we maintain the sum of the current window.

We first calculate the sum of the initial window containing `k` elements.

For every subsequent window:
- Subtract the element that leaves the window.
- Add the new element that enters the window.
- Update `max_sum` if the current window sum is larger.

Since every window has the same size `k`, the window with the maximum sum will also have the maximum average.

Therefore, we only need to track the maximum sum and divide it by `k` once at the end.

This avoids repeatedly calculating window sums and reduces the time complexity from O(n * k) to O(n).

Time Complexity:
O(n)
The initial window sum takes O(k), and the remaining elements are processed once. Overall, O(n).

Space Complexity:
O(1)
Only `cur_sum`, `max_sum`, and a few variables are maintained.

# ----------------------------------
# Optimized / Fixed-Size Sliding Window
# ----------------------------------

class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        max_sum=float('-inf')
        l=0
        r=l+k-1
        while r<len(nums):
            if l==0:
                cur_sum=sum(nums[l:r+1])
            else:
                cur_sum=cur_sum-nums[l-1]+nums[r]
            max_sum=max(max_sum,cur_sum)
            l+=1
            r+=1
        return max_sum/k
