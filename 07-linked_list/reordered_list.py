"""
========================================================
PROBLEM: REORDER LIST
TOPIC: LINKED LIST
APPROACH: FIND MIDDLE + REVERSE + MERGE
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
You are given the head of a singly linked list.
You must reorder the list in this form:
L0 -> L1 -> L2 -> ... -> Ln-1 -> Ln
Becomes:
L0 -> Ln -> L1 -> Ln-1 -> L2 -> Ln-2 -> ...
In simple words:
1. Take the first node.
2. Take the last node.
3. Take the second node.
4. Take the second-last node.
5. Continue alternating until all nodes are used.
IMPORTANT:
You must not change the values inside the nodes.
You can only change the connections between nodes.
The function changes the existing linked list directly.
It does not need to return a new linked list.
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
head = [1, 2, 3, 4]
Output:
[1, 4, 2, 3]
Explanation:
Original:
1 -> 2 -> 3 -> 4
Reordered:
1 -> 4 -> 2 -> 3
Example 2:
Input:
head = [1, 2, 3, 4, 5]
Output:
[1, 5, 2, 4, 3]
Explanation:
Original:
1 -> 2 -> 3 -> 4 -> 5
Reordered:
1 -> 5 -> 2 -> 4 -> 3
Example 3:
Input:
head = [1, 2]
Output:
[1, 2]
Explanation:
There are only two nodes.
Their order is already correct.
Example 4:
Input:
head = [1]
Output:
[1]
Explanation:
A single node does not need reordering.
3. MY APPROACH: THREE MAIN STEPS
--------------------------------------------------------
We use three main operations:
STEP 1: FIND THE MIDDLE OF THE LINKED LIST
We use two pointers:
slow
fast
Both start at the head.
slow moves one node at a time.
fast moves two nodes at a time.
When fast reaches the end, slow is around the middle.
This helps us divide the list into two parts.
STEP 2: REVERSE THE SECOND HALF
We start from the middle.
We reverse the links in the second half.
Example:
Before reversing:
3 -> 4 -> 5
After reversing:
5 -> 4 -> 3
We use three pointers:
prev
curr
temp
STEP 3: MERGE THE TWO HALVES
We take one node from the first half.
Then one node from the reversed second half.
We repeat this process.
Example:
First half:
1 -> 2
Reversed second half:
5 -> 4 -> 3
Merge:
1 -> 5 -> 2 -> 4 -> 3
IMPORTANT:
We change node connections.
We do not create new nodes for the reordered list.
4. PYTHON SOLUTION
--------------------------------------------------------
"""
# ------------------------------------------------------
# LINKED LIST NODE
# ------------------------------------------------------
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# ------------------------------------------------------
# REORDER LIST SOLUTION
# ------------------------------------------------------
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        # STEP 0: Handle an empty linked list
        if head is None:
            return
        # STEP 1: Find the middle using slow and fast pointers
        slow = head
        fast = head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        # STEP 2: Reverse the second half
        prev = None
        curr = slow
        while curr is not None:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        # STEP 3: Merge the first half and reversed second half
        first = head
        second = prev
        while second.next is not None:
            temp = first.next
            first.next = second
            first = temp
            temp = second.next
            second.next = first
            second = temp

"""
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
A. CREATE THE LINKED LIST NODE
--------------------------------------------------------
class ListNode:
Creates a class called ListNode.
A linked list is made of nodes.
Each node contains two things:
1. val: The value stored inside the node.
2. next: A reference to the next node.
Example:
1 -> 2 -> 3
Node 1 stores:
val = 1
next = Node 2
Node 2 stores:
val = 2
next = Node 3
Node 3 stores:
val = 3
next = None
def __init__(self, val=0, next=None):
This is the constructor.
Python runs it when we create a new node.
self:
Refers to the node being created.
val=0:
The default value is zero.
next=None:
By default, the node does not point to another node.
self.val = val
Stores the value inside the node.
self.next = next
Stores the reference to the next node.
B. CREATE THE SOLUTION CLASS AND FUNCTION
--------------------------------------------------------
class Solution:
Creates the class used by LeetCode.
def reorderList(self, head: ListNode | None) -> None:
Creates the function that reorders the linked list.
self:
Refers to the current Solution object.
head:
The first node of the linked list.
ListNode | None:
Means head can be a ListNode or None.
None:
Means the function does not return a value.
IMPORTANT:
The linked list itself is changed.
We do not return a new linked list.
C. HANDLE AN EMPTY LINKED LIST
--------------------------------------------------------
if head is None:
    return
This checks whether the linked list is empty.
If head is None, there is no first node.
There is nothing to reorder.
Therefore, we stop the function.
Example:
head = None
Result:
The function returns immediately.
WHY DO WE CHECK THIS?
Because we cannot access the next node of a list that does not exist.
D. INITIALIZE THE SLOW AND FAST POINTERS
--------------------------------------------------------
slow = head
fast = head
We create two pointers.
Both start at the first node.
slow:
Moves one node at a time.
fast:
Moves two nodes at a time.
Why do we need two pointers?
We want to find the middle of the linked list.
The fast pointer moves twice as quickly as the slow pointer.
When fast reaches the end, slow is around the middle.
Example:
1 -> 2 -> 3 -> 4 -> 5
Initially:
slow = 1
fast = 1
E. FIND THE MIDDLE OF THE LINKED LIST
--------------------------------------------------------
while fast is not None and fast.next is not None:
This loop continues while fast can safely move two steps.
Let's understand both conditions.
PART 1:
fast is not None
Checks that fast is pointing to an existing node.
PART 2:
fast.next is not None
Checks that another node exists after fast.
Why do we need both?
Because the next line moves fast two nodes.
If fast or fast.next does not exist, fast cannot move two steps.
The condition prevents an error.
INSIDE THE LOOP:
slow = slow.next
Moves slow forward by one node.
Example:
Before:
slow = 1
After:
slow = 2
fast = fast.next.next
Moves fast forward by two nodes.
Example:
Before:
fast = 1
After:
fast = 3
IMPORTANT:
slow moves one step.
fast moves two steps.
This is called the slow and fast pointer technique.
WHY DOES THIS FIND THE MIDDLE?
Because fast moves twice as quickly as slow.
When fast reaches the end, slow has travelled approximately half the list.
Example with five nodes:
1 -> 2 -> 3 -> 4 -> 5
Start:
slow = 1
fast = 1
First iteration:
slow = 2
fast = 3
Second iteration:
slow = 3
fast = 5
The loop stops because fast.next is None.
Therefore:
slow = 3
The middle node is 3.
IMPORTANT FOR EVEN-LENGTH LISTS:
For four nodes:
1 -> 2 -> 3 -> 4
Start:
slow = 1
fast = 1
First iteration:
slow = 2
fast = 3
Second iteration:
slow = 3
fast = None
The loop stops.
Therefore:
slow = 3
For an even-length list, slow points to the first node of the second half.
F. PREPARE POINTERS FOR REVERSING
--------------------------------------------------------
prev = None
curr = slow
We prepare two pointers.
prev:
Stores the previous node.
curr:
Stores the current node being processed.
Why does prev start as None?
Because the last node of the reversed list must point to None.
Why does curr start at slow?
Because slow identifies the beginning of the second half.
Example:
Original:
1 -> 2 -> 3 -> 4 -> 5
slow points to:
3
Therefore:
prev = None
curr = 3
G. REVERSE THE SECOND HALF
--------------------------------------------------------
while curr is not None:
This loop visits every node in the second half.
We reverse the links one by one.
INSIDE THE LOOP:
1. SAVE THE NEXT NODE
temp = curr.next
Stores the node after curr.
Why?
Because we are about to change curr.next.
If we do not save the next node first, we could lose access to the rest of the list.
Example:
3 -> 4 -> 5
curr = 3
temp = 4
2. REVERSE THE CURRENT NODE'S LINK
curr.next = prev
Changes the current node's next reference.
Instead of pointing forward, it points backward.
Example:
Before:
3 -> 4
After:
3 -> None
At this moment, node 3 is the end of the reversed part.
3. MOVE prev FORWARD
prev = curr
Moves prev to the current node.
Example:
prev = 3
4. MOVE curr FORWARD
curr = temp
Moves curr to the next node we saved.
Example:
curr = 4
The loop repeats.
COMPLETE REVERSAL EXAMPLE:
Original second half:
3 -> 4 -> 5 -> None
After processing node 3:
3 -> None
After processing node 4:
4 -> 3 -> None
After processing node 5:
5 -> 4 -> 3 -> None
At the end:
prev = 5
curr = None
IMPORTANT:
prev is now the head of the reversed second half.
H. PREPARE THE TWO LISTS FOR MERGING
--------------------------------------------------------
first = head
second = prev
We create two pointers.
first:
Points to the beginning of the original first half.
second:
Points to the beginning of the reversed second half.
Example:
Original first half:
1 -> 2
Reversed second half:
5 -> 4 -> 3
Therefore:
first = 1
second = 5
We will connect these nodes alternately.
I. CHECK WHETHER THE SECOND HALF HAS MORE NODES
--------------------------------------------------------
while second.next is not None:
This loop continues while second has a node after it.
Why do we use second.next?
Because the first half can have the same number of nodes as the second half, or one fewer node.
For an odd-length list, the reversed second half contains one extra middle node.
We do not need to move that extra node.
Example:
First half:
1 -> 2
Second half:
5 -> 4 -> 3
After connecting:
1 -> 5 -> 2 -> 4 -> 3
The node 3 remains at the end.
The condition prevents unnecessary merging and helps avoid creating a cycle.
J. SAVE THE NEXT NODE IN THE FIRST HALF
--------------------------------------------------------
temp = first.next
Stores the node after first.
Why?
Because we are about to change first.next.
We must save the original next node before changing the connection.
Example:
First half:
1 -> 2
first = 1
temp = 2
K. CONNECT THE FIRST NODE TO THE SECOND NODE
--------------------------------------------------------
first.next = second
Connects the current first-half node to the current second-half node.
Example:
Before:
1 -> 2
5 -> 4 -> 3
After:
1 -> 5
The node 1 now points to node 5.
L. MOVE THE FIRST POINTER FORWARD
--------------------------------------------------------
first = temp
Moves first to the next node in the original first half.
Example:
first = 2
We saved this node before changing the link.
M. SAVE THE NEXT NODE IN THE SECOND HALF
--------------------------------------------------------
temp = second.next
Stores the node after second.
Why?
Because we are about to change second.next.
Example:
Second half:
5 -> 4 -> 3
second = 5
temp = 4
N. CONNECT THE SECOND NODE TO THE FIRST NODE
--------------------------------------------------------
second.next = first
Connects the current second-half node to the next first-half node.
Example:
Before:
1 -> 5
2 -> ...
After:
1 -> 5 -> 2
Now the first two pairs are connected.
O. MOVE THE SECOND POINTER FORWARD
--------------------------------------------------------
second = temp
Moves second to the next node in the reversed second half.
Example:
second = 4
The loop repeats until the second half has no additional node to merge.
P. FINAL RESULT
--------------------------------------------------------
The function changes the links directly.
It does not need:
return head
The reordered list is available through the original head.
Example:
Original:
1 -> 2 -> 3 -> 4 -> 5
Final:
1 -> 5 -> 2 -> 4 -> 3
6. COMPLETE DRY RUN: EVEN-LENGTH LIST
--------------------------------------------------------
Input:
head = [1, 2, 3, 4]
STEP 1: FIND THE MIDDLE
Initial:
slow = 1
fast = 1
Iteration 1:
slow moves one step:
slow = 2
fast moves two steps:
fast = 3
Iteration 2:
slow moves one step:
slow = 3
fast moves two steps:
fast = None
The loop stops.
Result:
slow = 3
The second half starts at node 3.
STEP 2: REVERSE THE SECOND HALF
Original second half:
3 -> 4 -> None
Initial:
prev = None
curr = 3
ITERATION 1:
temp = curr.next
temp = 4
curr.next = prev
3 -> None
prev = curr
prev = 3
curr = temp
curr = 4
ITERATION 2:
temp = curr.next
temp = None
curr.next = prev
4 -> 3 -> None
prev = curr
prev = 4
curr = temp
curr = None
The loop stops.
Reversed second half:
4 -> 3 -> None
STEP 3: MERGE THE TWO HALVES
First half:
1 -> 2
Reversed second half:
4 -> 3
Initial:
first = 1
second = 4
ITERATION 1:
temp = first.next
temp = 2
first.next = second
1 -> 4
first = temp
first = 2
temp = second.next
temp = 3
second.next = first
4 -> 2
second = temp
second = 3
Current reordered list:
1 -> 4 -> 2
ITERATION 2:
Check:
second.next is None.
The while loop stops.
The remaining node 3 is already connected.
FINAL RESULT:
1 -> 4 -> 2 -> 3
Output:
[1, 4, 2, 3]
7. COMPLETE DRY RUN: ODD-LENGTH LIST
--------------------------------------------------------
Input:
head = [1, 2, 3, 4, 5]
STEP 1: FIND THE MIDDLE
Initial:
slow = 1
fast = 1
Iteration 1:
slow = 2
fast = 3
Iteration 2:
slow = 3
fast = 5
The loop stops because fast.next is None.
Result:
slow = 3
Second half:
3 -> 4 -> 5
STEP 2: REVERSE THE SECOND HALF
Initial:
prev = None
curr = 3
After reversing all nodes:
5 -> 4 -> 3 -> None
Therefore:
prev = 5
STEP 3: MERGE THE TWO HALVES
First half:
1 -> 2
Reversed second half:
5 -> 4 -> 3
Initial:
first = 1
second = 5
ITERATION 1:
Save first.next:
temp = 2
Connect:
1 -> 5
Move first:
first = 2
Save second.next:
temp = 4
Connect:
5 -> 2
Move second:
second = 4
Current result:
1 -> 5 -> 2
ITERATION 2:
Save first.next:
temp = None
Connect:
2 -> 4
Move first:
first = None
Save second.next:
temp = 3
Connect:
4 -> None
Move second:
second = 3
The loop stops because second.next is None.
The remaining node 3 is already at the end.
FINAL RESULT:
1 -> 5 -> 2 -> 4 -> 3
Output:
[1, 5, 2, 4, 3]
8. WHY THIS ALGORITHM WORKS
--------------------------------------------------------
The algorithm solves the problem using three operations.
1. FIND THE MIDDLE
The slow and fast pointers divide the list into two parts.
2. REVERSE THE SECOND HALF
Reversing the second half gives us the nodes in the order we need.
3. MERGE THE TWO HALVES
We connect one node from the first half and one node from the reversed second half.
This creates the required order:
First -> Last -> Second -> Second-last -> ...
IMPORTANT:
We do not change any node's value.
We only change the next references.
9. TIME COMPLEXITY
--------------------------------------------------------
O(N)
Where:
N = Number of nodes in the linked list.
The algorithm has three main stages.
STAGE 1: FIND THE MIDDLE
The slow and fast pointers travel through the linked list.
The loop processes approximately half the nodes.
Time:
O(N)
STAGE 2: REVERSE THE SECOND HALF
We visit each node in the second half once.
The second half contains approximately N/2 nodes.
Time:
O(N)
STAGE 3: MERGE THE TWO HALVES
We connect the nodes from both halves.
Each node is processed at most once.
Time:
O(N)
TOTAL TIME COMPLEXITY:
O(N) + O(N) + O(N)
O(3N)
We remove the constant 3 in Big O notation.
TIME COMPLEXITY = O(N)
IMPORTANT:
The three loops are not nested inside one another.
They run one after another.
Therefore, their running times are added, not multiplied.
10. SPACE COMPLEXITY
--------------------------------------------------------
O(1)
We use a fixed number of pointers:
slow
fast
prev
curr
temp
first
second
We also use the existing linked list nodes.
We do not create another list whose size depends on N.
We do not use recursion.
The number of extra variables stays constant even if the linked list becomes very large.
Therefore:
SPACE COMPLEXITY = O(1)
IMPORTANT:
We reverse and merge the existing nodes in place.
This is why the algorithm uses constant extra space.
11. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: EMPTY LIST
Input:
[]
Expected:
[]
Reason:
head is None.
The function returns immediately.
EDGE CASE 2: ONE NODE
Input:
[1]
Expected:
[1]
Reason:
There is nothing to reorder.
EDGE CASE 3: TWO NODES
Input:
[1, 2]
Expected:
[1, 2]
Reason:
The list is already in the required order.
EDGE CASE 4: THREE NODES
Input:
[1, 2, 3]
Expected:
[1, 3, 2]
Reason:
The first node stays first.
The last node moves to the second position.
The middle node stays last.
EDGE CASE 5: FOUR NODES
Input:
[1, 2, 3, 4]
Expected:
[1, 4, 2, 3]
Reason:
The first and last nodes are connected first.
Then the second and third nodes.
EDGE CASE 6: FIVE NODES
Input:
[1, 2, 3, 4, 5]
Expected:
[1, 5, 2, 4, 3]
Reason:
The middle node remains at the end.
EDGE CASE 7: SIX NODES
Input:
[1, 2, 3, 4, 5, 6]
Expected:
[1, 6, 2, 5, 3, 4]
Reason:
The first and last nodes alternate.
EDGE CASE 8: DUPLICATE VALUES
Input:
[1, 1, 2, 2]
Expected:
[1, 2, 1, 2]
Reason:
The algorithm works with node positions.
It does not depend on values being unique.
EDGE CASE 9: NEGATIVE VALUES
Input:
[-1, -2, -3, -4]
Expected:
[-1, -4, -2, -3]
Reason:
The algorithm changes links, not values.
EDGE CASE 10: LONG LIST
Input:
[1, 2, 3, 4, 5, 6, 7, 8]
Expected:
[1, 8, 2, 7, 3, 6, 4, 5]
Reason:
The same three steps work for larger lists.
12. MY LEARNING CHECKLIST
========================================================
[ ] I understand what a singly linked list is.
[ ] I understand what head represents.
[ ] I understand what a ListNode contains.
[ ] I understand what the next reference does.
[ ] I understand why the function returns None.
[ ] I understand why we check for an empty list.
[ ] I understand what a pointer means.
[ ] I understand the slow and fast pointer technique.
[ ] I understand why slow moves one step.
[ ] I understand why fast moves two steps.
[ ] I understand how the middle is found.
[ ] I understand how even-length lists are divided.
[ ] I understand how odd-length lists are divided.
[ ] I understand why prev starts as None.
[ ] I understand why curr starts at slow.
[ ] I understand why temp saves curr.next.
[ ] I understand why curr.next = prev reverses a link.
[ ] I understand why prev = curr moves the previous pointer.
[ ] I understand why curr = temp moves the current pointer.
[ ] I understand how the second half is reversed.
[ ] I understand why prev becomes the new head of the reversed half.
[ ] I understand why first starts at head.
[ ] I understand why second starts at prev.
[ ] I understand why temp saves first.next.
[ ] I understand how first.next = second connects two nodes.
[ ] I understand why first moves to temp.
[ ] I understand why temp saves second.next.
[ ] I understand how second.next = first connects the next node.
[ ] I understand why second moves to temp.
[ ] I understand why the merge loop checks second.next.
[ ] I understand how even-length lists are merged.
[ ] I understand how odd-length lists are merged.
[ ] I understand why node values are never changed.
[ ] I understand why time complexity is O(N).
[ ] I understand why space complexity is O(1).
[ ] I can write the solution without looking.
========================================================
"""
# ------------------------------------------------------
# TESTING HELPERS
# ------------------------------------------------------
def build_linked_list(values):
    dummy = ListNode(0)
    current = dummy
    for value in values:
        current.next = ListNode(value)
        current = current.next
    return dummy.next

def linked_list_to_list(head):
    result = []
    current = head
    while current is not None:
        result.append(current.val)
        current = current.next
    return result

# ------------------------------------------------------
# TEST RUNNER
# ------------------------------------------------------
solution = Solution()
test_cases = [
    ([], []),
    ([1], [1]),
    ([1, 2], [1, 2]),
    ([1, 2, 3], [1, 3, 2]),
    ([1, 2, 3, 4], [1, 4, 2, 3]),
    ([1, 2, 3, 4, 5], [1, 5, 2, 4, 3]),
    ([1, 2, 3, 4, 5, 6], [1, 6, 2, 5, 3, 4]),
    ([1, 1, 2, 2], [1, 2, 1, 2]),
    ([-1, -2, -3, -4], [-1, -4, -2, -3]),
    ([1, 2, 3, 4, 5, 6, 7, 8], [1, 8, 2, 7, 3, 6, 4, 5])
]
passed = 0
print("REORDER LIST - TEST RESULTS")
print("----------------------------------------------")
for values, expected in test_cases:
    head = build_linked_list(values)
    solution.reorderList(head)
    actual = linked_list_to_list(head)
    print("Input:", values)
    print("Expected:", expected)
    print("Actual:", actual)
    if actual == expected:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("----------------------------------------------")
print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")