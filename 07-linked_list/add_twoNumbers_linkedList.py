
"""
============================================================
LEETCODE 2 — ADD TWO NUMBERS
Topic: Linked List | Approach: Iteration + Carry
============================================================

PROBLEM
You are given two linked lists. Each linked list represents a
non-negative integer.
The digits are stored in REVERSE ORDER.
Each node contains one digit.
Add the two numbers and return the sum as a NEW linked list.
IMPORTANT:
The head node represents the ONES digit, not the largest digit.

Example:
l1 = 2 -> 4 -> 3 represents 342
l2 = 5 -> 6 -> 4 represents 465
342 + 465 = 807
Answer = 7 -> 0 -> 8

Why is the answer reversed?
Because the input digits are stored in reverse order.
The ones digit comes first, so the result must also be stored
in reverse order.

CORE IDEA
We add one pair of digits at a time, starting from the head.
We also carry any extra value into the next calculation.

For every position:
total = digit1 + digit2 + carry
digit = total % 10
carry = total // 10

Example:
8 + 7 = 15
The current result digit is 5.
The carry for the next position is 1.

If one linked list ends before the other, use 0 for its digit.
Continue while either list has nodes OR a carry remains.

LeetCode provides ListNode. We include it here for local testing.
============================================================
"""

# ============================================================
# 1. LINKED LIST NODE
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# ============================================================
# 2. SOLUTION
# ============================================================

class Solution:
    def addTwoNumbers(self, l1: ListNode | None,
                      l2: ListNode | None) -> ListNode | None:

        # Starter node for building the result.
        dummy = ListNode(0)

        # Always points to the last node in the result.
        current = dummy

        # Stores the carry from the previous addition.
        carry = 0

        # Continue while either input has digits or carry remains.
        while l1 or l2 or carry:

            # Read the current digit from each list.
            # If a list has ended, use 0.
            x = l1.val if l1 else 0
            y = l2.val if l2 else 0

            # Add both digits and the previous carry.
            total = x + y + carry

            # Calculate the carry for the next position.
            carry = total // 10

            # Calculate the digit to put in the result.
            digit = total % 10

            # Create a new node and connect it to the result.
            current.next = ListNode(digit)

            # Move current to the new last node.
            current = current.next

            # Move l1 forward if it still has a node.
            if l1:
                l1 = l1.next

            # Move l2 forward if it still has a node.
            if l2:
                l2 = l2.next

        # Skip the starter node and return the real result.
        return dummy.next


"""
============================================================
3. ELS10 LINE-BY-LINE EXPLANATION
============================================================

A. UNDERSTANDING THE NODE CLASS

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

What is a linked-list node?
A node is one object that stores:
1. A value.
2. A reference to the next node.

self.val = val
Stores the digit inside the current node.

self.next = next
Stores the reference to the next node.
If there is no next node, next is None.

Example:
2 -> 4 -> 3

The first node stores 2.
Its next points to the node storing 4.
The second node's next points to the node storing 3.
The final node's next is None.

A linked list does not need to store all nodes in one
continuous block of memory. Each node connects to another
node through its next reference.

B. UNDERSTANDING THE FUNCTION

def addTwoNumbers(self, l1, l2):

l1 is the first input linked list.
l2 is the second input linked list.

We do not convert the linked lists into normal integers.
We process their digits directly.

Why?
The problem is designed to test linked-list traversal,
pointer movement, carry handling, and result construction.

C. dummy = ListNode(0)

Creates a starter node with value 0.

This is called a DUMMY NODE or SENTINEL NODE.

Why do we need it?
Without a dummy node, we would need special logic to handle
the first result node separately.

The dummy node gives us a fixed starting point.
Every real result node can be attached using current.next.

Example:
dummy -> 7 -> 0 -> 8

The dummy node is not part of the actual answer.
We return dummy.next, which points to 7.

D. current = dummy

current is a pointer to the last node in our result list.

At the beginning:
dummy -> None
current points to dummy.

After creating the first result node:
dummy -> 7
         ^
       current

After creating the second result node:
dummy -> 7 -> 0
              ^
            current

We move current forward every time we create a new node.

IMPORTANT:
dummy stays at the beginning.
current moves through the result list.

This is why we can return dummy.next at the end.

E. carry = 0

carry stores the extra value that must be added to the
next digit position.

Example:
8 + 7 = 15

We cannot store 15 in one digit because each node represents
one decimal digit.

So:
15 % 10 = 5  -> store 5
15 // 10 = 1 -> carry 1

The next position must include that carry.

F. while l1 or l2 or carry:

This is the main loop.

It means:
Continue if l1 has a node,
OR l2 has a node,
OR carry is not zero.

Python treats a non-None object as True.
It treats None as False.
The integer 0 is also False.

Why do we check all three conditions?

1. l1:
   We still have digits to process in the first number.

2. l2:
   We still have digits to process in the second number.

3. carry:
   We may need to create one final result node.

CRITICAL EXAMPLE:
999 + 1 = 1000

The input lists are:
9 -> 9 -> 9
1

After processing all three positions:
0 -> 0 -> 0

But carry is still 1.

If the loop only checked l1 and l2, it would stop.
The final 1 would be lost.

Checking carry makes the loop run one more time.
It creates the final node containing 1.

G. x = l1.val if l1 else 0

This is a Python conditional expression.

It means:
If l1 exists, take its current node value.
Otherwise, use 0.

Example:
l1 = 2 -> 4 -> 3
Current digit = 2
Therefore x = 2.

But suppose l1 has already ended.
Then l1 is None.
Therefore x = 0.

Why use 0?
Because numbers can have different lengths.
A missing digit contributes nothing to the addition.

H. y = l2.val if l2 else 0

Works exactly like x, but reads the second linked list.

Example:
l2 = 5 -> 6 -> 4
Current digit = 5
Therefore y = 5.

If l2 has ended, y becomes 0.

IMPORTANT:
We do not stop just because one list ends.
The other list may still contain digits.

I. total = x + y + carry

Adds three values:
1. Current digit from l1.
2. Current digit from l2.
3. Carry from the previous position.

Example:
x = 4
y = 6
carry = 0

total = 4 + 6 + 0
total = 10

The total can be greater than 9.
That is why we need to calculate both a digit and a carry.

J. carry = total // 10

The // operator performs INTEGER DIVISION.
It divides and removes the decimal part.

Example:
10 // 10 = 1
15 // 10 = 1
9 // 10 = 0

The result becomes the carry for the next position.

For decimal addition, the carry is the amount that moves
into the next higher digit position.

K. digit = total % 10

The % operator gives the REMAINDER after division.

Example:
10 % 10 = 0
15 % 10 = 5
9 % 10 = 9

This gives the digit we must store in the current result node.

Remember:
carry = total // 10
digit = total % 10

The order of these calculations does not change the result.
Both use the same total.

L. current.next = ListNode(digit)

Creates a new node containing the calculated digit.

Then connects that node to the current last node.

Example:
Before:
dummy -> 7

After:
dummy -> 7 -> 0

The new node stores 0.
The next reference of the previous last node now points to it.

We are BUILDING A NEW LINKED LIST.
We are not changing the values of the original input nodes.

M. current = current.next

Moves current to the node we just created.

Why?
Because current must always point to the last node in the
result list.

If we do not move current forward, the next node may be
attached in the wrong place and we can lose earlier nodes.

N. if l1:
       l1 = l1.next

Checks whether l1 still points to a real node.

If it does, move to the next node.

Example:
Before:
l1 = 2 -> 4 -> 3
     ^

After:
l1 = 2 -> 4 -> 3
          ^

Now l1 points to 4.

If l1 is None, we do not try to access l1.next.
That prevents an error.

O. if l2:
       l2 = l2.next

Does the same operation for the second linked list.

IMPORTANT:
We move both input pointers independently.
One list may be longer than the other.

P. return dummy.next

Returns the first real result node.

Why not return dummy?
Because dummy is only a starter node.
Its value is 0 and it is not part of the answer.

Example:
dummy -> 7 -> 0 -> 8

dummy.next points to 7.

Returned answer:
7 -> 0 -> 8

============================================================
4. DRY RUN 1 — NORMAL ADDITION
============================================================

Input:
l1 = 2 -> 4 -> 3  (342)
l2 = 5 -> 6 -> 4  (465)

Expected:
342 + 465 = 807
Result = 7 -> 0 -> 8

INITIAL STATE:
dummy -> None
current points to dummy
carry = 0

ITERATION 1 — ONES POSITION

x = 2
y = 5
carry = 0

total = 2 + 5 + 0 = 7
carry = 7 // 10 = 0
digit = 7 % 10 = 7

Create node 7.

Result:
dummy -> 7

Move current to node 7.
Move l1 from 2 to 4.
Move l2 from 5 to 6.

ITERATION 2 — TENS POSITION

x = 4
y = 6
carry = 0

total = 4 + 6 + 0 = 10
carry = 10 // 10 = 1
digit = 10 % 10 = 0

Create node 0.

Result:
dummy -> 7 -> 0

Move current to node 0.
Move l1 from 4 to 3.
Move l2 from 6 to 4.

ITERATION 3 — HUNDREDS POSITION

x = 3
y = 4
carry = 1

total = 3 + 4 + 1 = 8
carry = 8 // 10 = 0
digit = 8 % 10 = 8

Create node 8.

Result:
dummy -> 7 -> 0 -> 8

Move current to node 8.
Both input lists now end.
carry = 0.

The loop stops.

Return dummy.next.

FINAL ANSWER:
7 -> 0 -> 8
This represents 807.

============================================================
5. DRY RUN 2 — FINAL CARRY
============================================================

Input:
l1 = 9 -> 9 -> 9  (999)
l2 = 1            (1)

Expected:
999 + 1 = 1000
Result = 0 -> 0 -> 0 -> 1

ITERATION 1

x = 9
y = 1
carry = 0

total = 9 + 1 + 0 = 10
digit = 10 % 10 = 0
carry = 10 // 10 = 1

Result:
0
Carry = 1

ITERATION 2

x = 9
y = 0
carry = 1

Why y = 0?
Because the second linked list has ended.

total = 9 + 0 + 1 = 10
digit = 0
carry = 1

Result:
0 -> 0

ITERATION 3

x = 9
y = 0
carry = 1

total = 9 + 0 + 1 = 10
digit = 0
carry = 1

Result:
0 -> 0 -> 0

ITERATION 4 — IMPORTANT

Now both input lists have ended.
l1 = None
l2 = None
But carry = 1.

The loop condition is:
while l1 or l2 or carry

It is still True because carry is 1.

x = 0
y = 0
carry = 1

total = 0 + 0 + 1 = 1
digit = 1
carry = 0

Create the final node.

Result:
0 -> 0 -> 0 -> 1

Now:
l1 = None
l2 = None
carry = 0

The loop stops.

FINAL ANSWER:
0 -> 0 -> 0 -> 1
This represents 1000.

============================================================
6. DRY RUN 3 — DIFFERENT LIST LENGTHS
============================================================

Input:
l1 = 1 -> 8  (81)
l2 = 9 -> 9 -> 9  (999)

Expected:
81 + 999 = 1080
Result = 0 -> 8 -> 0 -> 1

ITERATION 1:
x = 1, y = 9, carry = 0
total = 10
digit = 0, carry = 1

ITERATION 2:
x = 8, y = 9, carry = 1
total = 18
digit = 8, carry = 1

ITERATION 3:
l1 has ended, so x = 0.
y = 9, carry = 1
total = 10
digit = 0, carry = 1

ITERATION 4:
Both lists have ended, but carry = 1.
x = 0, y = 0
total = 1
digit = 1, carry = 0

FINAL ANSWER:
0 -> 8 -> 0 -> 1
This represents 1080.

This example proves why we need:
1. A default value of 0 for missing digits.
2. A loop condition that checks carry.

============================================================
7. TIME COMPLEXITY
============================================================

O(max(m, n))

m = number of nodes in the first linked list.
n = number of nodes in the second linked list.

Why?

The algorithm processes one position per loop iteration.
Each input node is visited once.
The longer list determines how many digit positions we process.

There can also be one final iteration for a remaining carry.

Therefore:
Time complexity = O(max(m, n)).

============================================================
8. SPACE COMPLEXITY
============================================================

AUXILIARY SPACE: O(1)

We use a fixed number of extra variables:
dummy, current, carry, x, y, total, and digit.

We do not create another data structure to store the input
digits or copy the input lists.

OUTPUT SPACE: O(max(m, n))

We create a new linked list for the answer.
It can contain at most max(m, n) + 1 nodes.

The extra one is needed when the final addition produces
a carry.

IMPORTANT DIFFERENCE:
Auxiliary space excludes the required output.
If we count the result linked list too, total additional
space is O(max(m, n)).

============================================================
9. EDGE CASES
============================================================

1. ZERO + ZERO
   Input: [0] + [0]
   Output: [0]
   Confirms that zero is handled correctly.

2. DIFFERENT LIST LENGTHS
   Input: [1] + [9, 9]
   Output: [0, 0, 1]
   Confirms missing digits are treated as zero.

3. CARRY BETWEEN DIGITS
   Input: [9, 1] + [1, 8]
   Output: [0, 0, 1]
   Confirms carry is added to the next position.

4. FINAL CARRY
   Input: [9, 9, 9] + [1]
   Output: [0, 0, 0, 1]
   Confirms the loop does not lose the final carry.

5. NO CARRY
   Input: [1, 2] + [3, 4]
   Output: [4, 6]
   Confirms normal addition.

6. ONE LIST IS LONGER
   Input: [1, 8] + [0]
   Output: [1, 8]
   Confirms the longer list continues to be processed.

============================================================
10. TEST RUNNER
============================================================

The test runner converts Python lists into linked lists.
It calls our solution and converts the result back into
a Python list so we can compare it with the expected answer.
"""

# ============================================================
# 11. BUILD A LINKED LIST FOR TESTING
# ============================================================

def build_list(digits):
    dummy = ListNode(0)
    current = dummy

    for digit in digits:
        current.next = ListNode(digit)
        current = current.next

    return dummy.next


# ============================================================
# 12. CONVERT LINKED LIST TO PYTHON LIST
# ============================================================

def to_list(head):
    result = []

    while head:
        result.append(head.val)
        head = head.next

    return result


# ============================================================
# 13. RUN TESTS
# ============================================================

def run_tests():
    tests = [
        ([2, 4, 3], [5, 6, 4], [7, 0, 8]),
        ([0], [0], [0]),
        ([9, 9, 9], [1], [0, 0, 0, 1]),
        ([1], [9, 9], [0, 0, 1]),
        ([1, 8], [0], [1, 8]),
        ([5], [5], [0, 1]),
        ([1, 2], [3, 4], [4, 6]),
        ([9, 1], [1, 8], [0, 0, 1]),
    ]

    solution = Solution()
    passed = 0

    for a, b, expected in tests:
        l1 = build_list(a)
        l2 = build_list(b)

        result = solution.addTwoNumbers(l1, l2)
        actual = to_list(result)

        assert actual == expected, (
            f"FAILED: {a} + {b}. "
            f"Expected {expected}, got {actual}"
        )

        print(f"PASS: {a} + {b} = {actual}")
        passed += 1

    print(f"\n{passed}/{len(tests)} tests passed!")


"""
============================================================
14. ENGINEERING CHECKLIST
============================================================

LINKED LIST UNDERSTANDING
[ ] I understand what a node stores.
[ ] I understand how next connects nodes.
[ ] I understand why we use a dummy node.
[ ] I understand the difference between dummy and current.
[ ] I understand why we create a new result list.

ALGORITHM UNDERSTANDING
[ ] I understand why digits are stored in reverse order.
[ ] I understand why we add from the head.
[ ] I understand how carry works.
[ ] I understand // 10 and % 10.
[ ] I understand why a missing digit becomes 0.
[ ] I understand why each input pointer moves separately.
[ ] I understand why the loop checks carry.
[ ] I understand why we return dummy.next.

ENGINEERING UNDERSTANDING
[ ] I can explain the complete algorithm without memorizing it.
[ ] I can dry-run 342 + 465.
[ ] I can dry-run 999 + 1.
[ ] I can explain what happens when one list ends early.
[ ] I can explain the time complexity.
[ ] I can distinguish auxiliary space from output space.
[ ] I can identify the important edge cases.
[ ] I ran the tests and understood the results.

============================================================
15. RUN THE FILE
============================================================

Save the file as:
add_two_numbers.py

Run in the VS Code terminal or PowerShell:
py add_two_numbers.py

Expected final output:
8/8 tests passed!

============================================================
"""

if __name__ == "__main__":
    run_tests()
