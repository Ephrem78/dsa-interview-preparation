"""
LEETCODE 141 — LINKED LIST CYCLE
TOPIC: LINKED LIST
APPROACH: FLOYD'S CYCLE DETECTION (SLOW AND FAST POINTERS)
1. PROBLEM DESCRIPTION
Given the head of a singly linked list, determine whether the list contains a cycle.
A cycle exists when following the next pointers eventually brings us back to a node we have already visited.
Return True if a cycle exists. Otherwise, return False.
IMPORTANT:
LeetCode uses pos to describe where the last node connects. It is not passed to hasCycle().
2. EXAMPLE INPUT AND OUTPUT
Example 1:
Input: head = [3, 2, 0, -4], pos = 1
3 -> 2 -> 0 -> -4
     ^          |
     |__________|
Output: True
Explanation: The last node (-4) points back to the node at index 1 (2).
Example 2:
Input: head = [1, 2], pos = -1
Output: False
Explanation: The last node points to None.
Example 3:
Input: head = [1], pos = -1
Output: False
Explanation: The only node does not point back to itself.
3. MY APPROACH: FLOYD'S CYCLE DETECTION
We use two pointers:
slow moves one node at a time.
fast moves two nodes at a time.
Both pointers start at the head.
If there is no cycle, fast eventually reaches None.
If there is a cycle, fast eventually catches slow.
WHY DO THEY MEET?
Inside a cycle, fast gains one node on slow during every iteration.
Because the cycle contains a limited number of nodes, fast eventually catches slow.
"""
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def hasCycle(self, head: ListNode | None) -> bool:
        """Check whether the linked list contains a cycle."""
        if head is None:
            return False
        slow = head
        fast = head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False
"""
4. EXPLANATION OF IMPORTANT LINES
A. LINKED LIST NODE
class ListNode:
Defines the structure of one linked-list node.
def __init__(self, val=0, next=None):
This constructor runs whenever we create a node.
self.val = val stores the node's value.
self.next = next stores a reference to the next node.
None means there is no next node.
B. SOLUTION CLASS AND FUNCTION
class Solution:
Creates the class expected by LeetCode.
def hasCycle(self, head: ListNode | None) -> bool:
Defines the function that checks whether a cycle exists.
self refers to the current Solution object.
head represents the first node of the linked list.
ListNode | None means head can be a node or None.
-> bool means the function returns True or False.
C. CHECK AN EMPTY LINKED LIST
if head is None:
    return False
If head is None, there is no node to follow.
Therefore, a cycle cannot exist.
D. INITIALIZE THE POINTERS
slow = head
fast = head
Both pointers start at the first node.
They do not create copies of the nodes. They only store references.
slow moves one node at a time.
fast moves two nodes at a time.
E. CHECK WHETHER FAST CAN MOVE TWO STEPS
while fast is not None and fast.next is not None:
This loop continues while fast can safely move two steps.
fast is not None checks that fast points to an existing node.
fast.next is not None checks that another node exists after fast.
We need both conditions because the next operation uses fast.next.next.
IMPORTANT:
We use AND, not OR.
Both conditions must be True before fast can move two steps.
This prevents an error caused by accessing a missing node.
F. MOVE THE SLOW POINTER
slow = slow.next
Moves slow forward by one node.
G. MOVE THE FAST POINTER
fast = fast.next.next
Moves fast forward by two nodes.
First, fast moves to the next node.
Then it moves to the node after that.
H. CHECK WHETHER THE POINTERS MEET
if slow is fast:
    return True
The keyword is checks whether both pointers refer to the exact same node object.
We use is instead of comparing node values.
Two different nodes can contain the same value.
That does not mean they are the same node.
I. RETURN FALSE
return False
This runs when fast reaches the end of the linked list.
If fast or fast.next is None, fast cannot continue.
Therefore, no cycle exists.
5. COMPLETE DRY RUN: LINKED LIST WITH A CYCLE
Input:
3 -> 2 -> 0 -> -4
     ^          |
     |__________|
Connections:
3.next = 2
2.next = 0
0.next = -4
-4.next = 2
Initial:
slow = 3
fast = 3
Iteration 1:
slow moves one step: slow = 2
fast moves two steps: fast = 0
They are not at the same node.
Iteration 2:
slow moves one step: slow = 0
fast moves two steps: fast = 2
They are not at the same node.
Iteration 3:
slow moves one step: slow = -4
fast moves two steps: fast = 0
They are not at the same node.
Iteration 4:
slow moves one step: slow = 2
fast moves two steps: fast = -4
They are not at the same node.
Iteration 5:
slow moves one step: slow = 0
fast moves two steps: fast = 2
The pointers continue moving around the cycle.
Eventually, they point to the same node.
The condition slow is fast becomes True.
Result: return True.
6. COMPLETE DRY RUN: LINKED LIST WITHOUT A CYCLE
Input:
1 -> 2 -> 3 -> None
Initial:
slow = 1
fast = 1
Iteration 1:
slow moves one step: slow = 2
fast moves two steps: fast = 3
The pointers are not at the same node.
Check the while condition again:
fast is not None: True
fast.next is not None: False
The loop stops because fast has reached the last node.
Result: return False.
7. WHY THIS ALGORITHM WORKS
Floyd's Cycle Detection uses two pointers with different speeds.
Slow moves one node at a time.
Fast moves two nodes at a time.
If there is no cycle, fast reaches None.
If there is a cycle, fast eventually catches slow.
We do not need a set, array, or another linked list to remember visited nodes.
8. TIME COMPLEXITY
O(N)
N represents the number of nodes in the linked list.
If there is no cycle, fast travels through the list until it reaches the end.
If there is a cycle, fast enters the cycle and eventually catches slow.
The total number of pointer movements is proportional to N.
Each iteration performs a fixed number of operations.
Therefore, TIME COMPLEXITY = O(N).
9. SPACE COMPLEXITY
O(1) — CONSTANT EXTRA SPACE.
We use only two main pointer variables:
slow
fast
We do not create another linked list, an array, or a set of visited nodes.
The amount of extra memory remains constant even when the linked list becomes larger.
Therefore, SPACE COMPLEXITY = O(1).
10. EDGE CASES
1. Empty list: None -> False.
2. One node without a cycle: 1 -> None -> False.
3. One node pointing to itself: 1 -> 1 -> True.
4. Two nodes without a cycle: 1 -> 2 -> None -> False.
5. Two nodes forming a cycle: 1 -> 2 -> 1 -> True.
6. Cycle starts at the head: tail points to the first node -> True.
7. Cycle starts in the middle: tail points to a middle node -> True.
"""
def build_linked_list(values, pos=-1):
    """Build a linked list for local testing. pos=-1 means no cycle."""
    if not values:
        return None
    nodes = [ListNode(value) for value in values]
    for index in range(len(nodes) - 1):
        nodes[index].next = nodes[index + 1]
    if pos != -1:
        nodes[-1].next = nodes[pos]
    return nodes[0]
"""
11. TEST RUNNER
The test runner creates linked lists and connects the last node to the requested position.
It then checks whether hasCycle() returns the expected result.
"""
def run_tests():
    solution = Solution()
    test_cases = [
        ([3, 2, 0, -4], 1, True),
        ([1, 2], -1, False),
        ([1], -1, False),
        ([1], 0, True),
        ([1, 2], 0, True),
        ([1, 2, 3, 4], 2, True),
        ([], -1, False),
        ([1, 2, 3, 4, 5], -1, False)
    ]
    passed = 0
    print("LINKED LIST CYCLE - TEST RESULTS")
    print("--------------------------------")
    for values, pos, expected in test_cases:
        head = build_linked_list(values, pos)
        actual = solution.hasCycle(head)
        status = "PASS" if actual == expected else "FAIL"
        if actual == expected:
            passed += 1
        print(f"Input: {values}, pos={pos} | Expected: {expected} | Actual: {actual} | {status}")
    print("--------------------------------")
    print(f"FINAL RESULT: {passed}/{len(test_cases)} TESTS PASSED")
if __name__ == "__main__":
    run_tests()
"""
12. MY LEARNING CHECKLIST
[ ] I understand what a singly linked list is.
[ ] I understand what a cycle is.
[ ] I understand what head represents.
[ ] I understand what a ListNode contains.
[ ] I understand what the next pointer does.
[ ] I understand why an empty list has no cycle.
[ ] I understand why slow and fast start at head.
[ ] I understand why slow moves one step.
[ ] I understand why fast moves two steps.
[ ] I understand why the while condition uses AND.
[ ] I understand why fast and fast.next must exist.
[ ] I understand why we compare nodes using is.
[ ] I understand why equal values do not prove a cycle.
[ ] I understand why fast catches slow inside a cycle.
[ ] I understand why reaching None means no cycle.
[ ] I can dry-run a linked list with a cycle.
[ ] I can dry-run a linked list without a cycle.
[ ] I understand why time complexity is O(N).
[ ] I understand why space complexity is O(1).
[ ] I can write the solution without looking.
"""