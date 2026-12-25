# Hashmaps & Sets

This folder contains DSA problems that use hash maps and hash sets for efficient membership checking, frequency counting, and duplicate detection.

## Common Patterns Used

- Hash Map / Frequency Counting
- Hash Set / Membership Checking
- Hash Set / Duplicate Detection
- Character Frequency Counting
- Fixed-Size Frequency Signature
- Hashable Tuple as Dictionary Key
- Early Return
- Matrix Traversal
- Sequence Start Detection
- Boyer-Moore Voting Algorithm
- Top-K Frequency Tracking

## Problems Covered

Listed in the order I first solved/added them to this repository.

| # | Problem | Approach / Pattern |
|---:|---|---|
| 1 | [Jewels and Stones](https://leetcode.com/problems/jewels-and-stones/) | Hash Set, Membership Checking |
| 2 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Hash Set / Membership Tracking |
| 3 | [Ransom Note](https://leetcode.com/problems/ransom-note/) | Hash Map / Frequency Counting |
| 4 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Hash Map / Frequency Counting |
| 5 | [Maximum Number of Balloons](https://leetcode.com/problems/maximum-number-of-balloons/) | Hash Map / Fixed Required Frequencies |
| 6 | [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | Hash Set / Duplicate Detection, Matrix Traversal |
| 7 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Hash Map / Frequency Signature |
| 8 | [Majority Element](https://leetcode.com/problems/majority-element/) | Hash Map / Frequency Counting, Boyer-Moore Voting |
| 9 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Hash Set / Sequence Start Detection |
| 10 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Hash Map / Frequency Counting, Top-K Elements |

## Key Concepts Learned

- Hash maps store key-value pairs and provide average O(1) lookup, insertion, and deletion.
- Hash sets store unique values and provide average O(1) membership checking.
- Use a hash map when additional information such as frequency is required.
- Use a hash set when only existence/membership needs to be tracked.
- A tuple can be used as a hashable dictionary key for fixed-size frequency signatures.
- Boyer-Moore can find the majority element using O(1) auxiliary space.

## Complexity

Hash Map:
- Average lookup: O(1)
- Average insertion: O(1)
- Space: O(n) in the worst case

Hash Set:
- Average membership check: O(1)
- Average insertion: O(1)
- Space: O(n) in the worst case
