# Linked List

This folder contains linked-list DSA problems solved in Python.

The goal is to understand how nodes and pointers work, modify links safely, and compare solutions by their time and space complexity.

## Common Patterns Used

- Linked List Traversal
- Pointer Tracking
- In-Place Node Modification
- In-Place Reversal
- Dummy Node Technique
- Slow and Fast Pointers
- Floyd's Cycle Detection
- Two-Pointer Gap Technique
- Hash Map / Original-to-Copy Node Mapping
- Interweaving Nodes
- Merging Sorted Linked Lists

## Problems Covered

Listed in the order I first solved/added them to this repository. Multiple approaches for the same problem are documented in the corresponding solution file.

| # | Problem | Approach / Pattern |
|---:|---|---|
| 1 | [Remove Duplicates from Sorted List](https://leetcode.com/problems/remove-duplicates-from-sorted-list/) | Linked List Traversal, In-Place Modification |
| 2 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Iterative Traversal, Three Pointers, In-Place Reversal |
| 3 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Two-List Traversal, Dummy Node, In-Place Merging |
| 4 | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | Hash Set, Floyd's Cycle Detection |
| 5 | [Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | Two-Pass Length Counting, Slow and Fast Pointers |
| 6 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Two-Pass Length Counting, Two Pointers with Dummy Node |
| 7 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Hash Map (Two Passes), Interweaving Nodes (Three Passes) |

## Problem-Solving Flow

For each problem, I aim to follow this progression:

1. Understand the problem and linked-list structure.
2. Develop a straightforward solution.
3. Analyze time and space complexity.
4. Look for ways to reduce extra space or unnecessary traversal.
5. Implement the improved solution while preserving earlier approaches when relevant.
6. Record the final complexity and the reason the solution works.

## Key Ideas Practiced

- Use a pointer to traverse the list without losing access to the head.
- Check that a node and its `next` node exist before accessing their values.
- Update `current.next` to skip a node when it is safe to do so.
- In a sorted list, equal values appear next to each other, so duplicates can be removed in one pass.
- Use `prev`, `current`, and a saved `next` pointer to reverse links without losing the remaining list.
- Use a dummy node to simplify operations that may change the head.
- Use slow and fast pointers to find the middle or detect a cycle.
- Maintain a fixed pointer gap to locate a node relative to the end.
- Map original node objects to copied nodes when copying a list with random pointers.
- Interweave copied nodes with original nodes to assign random pointers without a hash map, then separate the two lists.

## Complexity Notes

The problems in this folder demonstrate several common complexity patterns:

- Single traversal and in-place pointer updates: O(n) time and O(1) auxiliary space.
- Hash-set cycle detection: O(n) average time and O(n) auxiliary space.
- Floyd's cycle detection: O(n) time and O(1) auxiliary space.
- Hash-map random-list copying: O(n) time and O(n) auxiliary space.
- Interweaving random-list copying: O(n) time and O(1) auxiliary space, excluding the newly created copied nodes.
