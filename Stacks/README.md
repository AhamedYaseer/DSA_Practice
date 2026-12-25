# Stacks

This folder contains DSA problems solved using the Stack data structure.

## Common Patterns Used

- Stack Simulation
- LIFO (Last In, First Out)
- Matching Parentheses
- Reverse Polish Notation
- Monotonic Stack
- Next Greater Element
- Minimum Tracking
- Index Tracking

## Problems Covered

Listed in the order I first solved/added them to this repository.

| # | Problem | Main Technique |
|---:|---|---|
| 1 | [Baseball Game](https://leetcode.com/problems/baseball-game/) | Stack Simulation |
| 2 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Stack / Matching Parentheses |
| 3 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Stack / Reverse Polish Notation |
| 4 | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Monotonic Stack / Next Greater Element |
| 5 | [Min Stack](https://leetcode.com/problems/min-stack/) | Two Stacks / Minimum Tracking |

## Complexity Goal

Stacks are commonly used when the most recently added element needs to be accessed first, following the LIFO principle.

Typical target:
- Time: O(n) for single-pass stack problems
- Space: O(n) in the worst case

For problems such as Daily Temperatures, a monotonic stack can reduce a brute-force O(n²) approach to O(n) because each index is pushed and popped at most once.
