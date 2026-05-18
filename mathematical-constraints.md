# Problem Definition: "All the Positive Integers and Also All the Integers?"

## Algorithm
Let a(1) = 1 and d(1) = 0. For k > 0, let x = a(k), and let
- P(k) = {a(1), a(2), ..., a(k)}
- D(k) = {d(1), d(2), ..., d(k)}

**Step 1:** If there is a negative integer h not in D(k) such that x + h is not in P(k), and x > 0, then let d(k+1) be the greatest such h, let a(k+1) = x + h, and return to Step 1; otherwise do Step 2.

**Step 2:** Let h be the least positive integer not in D(k) such that x + h is not in P(k). Let a(k+1) = x + h and d(k+1) = h, and do Step 1.

## Known Terms
a(k): 1, 2, 4, 3, 6, 10, 8, 5, 11, 7, 12, 19, 14, 22, 16, 9, ...
d(k): 0, 1, 2, -1, 3, 4, -2, -3, 6, -4, 5, 7, -5, 8, -6, -7, 9, ...

## Conjectures ($25 each, $100 total)
1. a(k) runs through all the positive integers
2. d(k) runs through all the integers
3. If d(k) > 0, then d(k+1) > 0 or d(k+2) > 0 or d(k+3) > 0
4. If d(k) < 0, then d(k+1) < 0 or d(k+2) < 0 or d(k+3) < 0

## Strategy
- Generate terms up to large N and verify conjectures empirically
- Look for structural patterns in the sequence
- Prove properties about the algorithm's coverage
- The core question: does the algorithm eventually produce every integer?
