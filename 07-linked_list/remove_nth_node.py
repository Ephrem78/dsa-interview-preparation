"""
========================================================
PROBLEM: REMOVE NTH NODE FROM END OF LIST
TOPIC: LINKED LIST
APPROACH: TWO POINTERS + DUMMY NODE
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given the head of a linked list and an integer n:
Remove the nth node from the end of the linked list.
Return the head of the modified linked list.
IMPORTANT:
We count nodes from the END of the linked list.
Example:
List: 1 -> 2 -> 3 -> 4 -> 5
n = 2
Counting from the end:
1st = 5
2nd = 4
Therefore, we remove node 4.
Result:
1 -> 2 -> 3 -> 5
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
head = [1, 2, 3, 4, 5]
n = 2
Output:
[1, 2, 3, 5]
Explanation:
The 2nd node from the end is 4.
We remove node 4.
Example 2:
Input:
head = [1]
n = 1
Output:
[]
Explanation:
The only node is also the 1st node from the end.
We remove it.
The linked list becomes empty.
Example 3:
Input:
head = [1, 2]
n = 1
Output:
[1]
Explanation:
The 1st node from the end is 2.
We remove node 2.
3. MY APPROACH: TWO POINTERS + DUMMY NODE
--------------------------------------------------------
I use three important references:
1. DUMMY
2. FRONT
3. BACK
DUMMY:
A temporary node placed before the original head.
It makes removing the first node easier.
FRONT:
Moves ahead first.
BACK:
Moves behind FRONT.
MY STEPS:
1. Create a dummy node.
2. Connect dummy.next to the original head.
3. Set front and back to the dummy node.
4. Move front n + 1 steps forward.
5. Move front and back together until front reaches None.
6. Back will be directly before the node we want to remove.
7. Skip the target node using back.next = back.next.next.
8. Return dummy.next.
WHY DO WE USE A DUMMY NODE?
Without a dummy node, removing the first node requires a special case.
Example:
1 -> 2 -> 3
If n = 3:
We must remove node 1.
The original head changes to node 2.
The dummy node gives us a node before the original head.
Therefore, we can remove the first node using the same deletion logic as every other node.
4. PYTHON SOLUTION
--------------------------------------------------------
"""
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0)
        dummy.next = head
        front = back = dummy
        for _ in range(n + 1):
            front = front.next
        while front is not None:
            front = front.next
            back = back.next
        back.next = back.next.next
        return dummy.next
"""
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
class ListNode:
Creates a class representing one node in a linked list.
Each node contains:
1. val = The value stored inside the node.
2. next = A reference to the next node.
def __init__(self, val=0, next=None):
This is the constructor.
It runs when we create a new ListNode.
val=0:
The default node value is zero.
next=None:
By default, the node does not point to another node.
self.val = val
Stores the value inside the current node.
self.next = next
Stores the reference to the next node.
Example:
node = ListNode(5)
node.val = 5
node.next = None
A. CREATE THE SOLUTION CLASS
--------------------------------------------------------
class Solution:
Creates the class containing our algorithm.
LeetCode commonly uses this structure.
def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
Creates the function removeNthFromEnd.
head:
The first node of the linked list.
ListNode | None:
The head can be a ListNode or None.
n:
The position of the node counted from the end.
-> ListNode | None:
The function returns the new head.
It may return None if the entire list becomes empty.
B. CREATE THE DUMMY NODE
--------------------------------------------------------
dummy = ListNode(0)
Creates a temporary node with value 0.
This node is not part of the original linked list.
It exists to simplify removing nodes.
Example:
Original:
1 -> 2 -> 3
After creating dummy:
dummy
The original list is not connected yet.
C. CONNECT DUMMY TO THE ORIGINAL HEAD
--------------------------------------------------------
dummy.next = head
Connects the dummy node to the original first node.
Example:
Original:
1 -> 2 -> 3
After connection:
dummy -> 1 -> 2 -> 3
Now dummy is before every node.
IMPORTANT:
dummy.next is the original head.
D. INITIALIZE FRONT AND BACK POINTERS
--------------------------------------------------------
front = back = dummy
Creates two references:
front
back
Both initially point to the dummy node.
Example:
dummy -> 1 -> 2 -> 3 -> 4 -> 5
front = dummy
back = dummy
WHY DO BOTH START AT DUMMY?
We want front to move ahead first.
After front moves n + 1 steps, both pointers will have a fixed distance.
When front reaches the end, back will be positioned directly before the node we want to remove.
E. MOVE FRONT AHEAD BY n + 1 STEPS
--------------------------------------------------------
for _ in range(n + 1):
    front = front.next
This loop moves front forward n + 1 times.
_:
A variable used when we do not need the loop counter.
range(n + 1):
Creates n + 1 loop iterations.
front = front.next:
Moves front to the next node.
WHY n + 1 STEPS?
We want front and back to have a distance of n + 1 links.
This distance makes back stop before the target node.
Example:
List:
dummy -> 1 -> 2 -> 3 -> 4 -> 5
n = 2
We move front 3 steps:
Step 1:
front = 1
Step 2:
front = 2
Step 3:
front = 3
Now:
front = node 3
back = dummy
The distance between front and back is 3 links.
F. MOVE BOTH POINTERS TOGETHER
--------------------------------------------------------
while front is not None:
    front = front.next
    back = back.next
The loop continues while front has not reached the end.
front = front.next:
Moves front one node forward.
back = back.next:
Moves back one node forward.
IMPORTANT:
Both pointers move the same distance.
The distance between them remains constant.
When front reaches None:
back is directly before the node we want to remove.
Example:
dummy -> 1 -> 2 -> 3 -> 4 -> 5
n = 2
Before this loop:
front = 3
back = dummy
Iteration 1:
front = 4
back = 1
Iteration 2:
front = 5
back = 2
Iteration 3:
front = None
back = 3
Now back points to node 3.
The target node is:
back.next = node 4
G. REMOVE THE TARGET NODE
--------------------------------------------------------
back.next = back.next.next
THIS IS THE MOST IMPORTANT LINE FOR DELETION.
Let's understand it.
Before deletion:
1 -> 2 -> 3 -> 4 -> 5
back points to node 3.
back.next points to node 4.
back.next.next points to node 5.
The statement:
back.next = back.next.next
Changes node 3's next reference.
Instead of pointing to node 4:
3 -> 4
It now points directly to node 5:
3 -> 5
The reference to node 4 is removed from the linked list.
Result:
1 -> 2 -> 3 -> 5
IMPORTANT:
We do not need to physically destroy node 4.
We remove it from the linked list by changing the references.
H. RETURN THE NEW HEAD
--------------------------------------------------------
return dummy.next
Returns the first node of the modified linked list.
WHY NOT RETURN head?
Because the original head may have been removed.
Example:
Original:
1 -> 2 -> 3
n = 3
We remove node 1.
Modified:
dummy -> 2 -> 3
The new head is node 2.
dummy.next points to node 2.
Therefore, returning dummy.next correctly returns the new head.
6. COMPLETE DRY RUN
--------------------------------------------------------
Input:
head = [1, 2, 3, 4, 5]
n = 2
INITIAL LINKED LIST:
dummy -> 1 -> 2 -> 3 -> 4 -> 5
INITIAL POINTERS:
front = dummy
back = dummy
STEP 1: MOVE FRONT n + 1 TIMES
n = 2
n + 1 = 3
Move 1:
front = 1
back = dummy
Move 2:
front = 2
back = dummy
Move 3:
front = 3
back = dummy
STEP 2: MOVE BOTH POINTERS
Iteration 1:
front = 4
back = 1
Iteration 2:
front = 5
back = 2
Iteration 3:
front = None
back = 3
The while loop stops.
STEP 3: IDENTIFY THE TARGET
back = node 3
back.next = node 4
Node 4 is the target.
STEP 4: REMOVE THE TARGET
Before:
1 -> 2 -> 3 -> 4 -> 5
Execute:
back.next = back.next.next
Node 3 now points directly to node 5.
After:
1 -> 2 -> 3 -> 5
STEP 5: RETURN THE NEW HEAD
dummy.next = node 1
Return:
[1, 2, 3, 5]
FINAL RESULT:
[1, 2, 3, 5]
7. WHY THE TWO-POINTER APPROACH WORKS
--------------------------------------------------------
The key idea is maintaining a fixed distance between front and back.
We move front ahead n + 1 steps first.
Then we move both pointers at the same speed.
When front reaches None:
back is exactly before the node we need to remove.
WHY n + 1?
Because back must stop one node before the target.
Example:
List:
1 -> 2 -> 3 -> 4 -> 5
n = 2
The target is node 4.
We need back to stop at node 3.
The dummy node gives us a starting position before node 1.
Moving front n + 1 steps creates the correct distance.
Then both pointers move together until front reaches None.
Back stops at node 3.
We can remove node 4 using:
back.next = back.next.next
8. TIME COMPLEXITY
--------------------------------------------------------
O(N)
Where:
N = Number of nodes in the linked list.
There are two loops.
1. FIRST LOOP
for _ in range(n + 1):
    front = front.next
This moves front n + 1 times.
Since n cannot be greater than the list length:
Time complexity = O(N)
2. SECOND LOOP
while front is not None:
    front = front.next
    back = back.next
This moves both pointers through the remaining nodes.
In the worst case, it visits the entire list.
Time complexity = O(N)
3. DELETION
back.next = back.next.next
This changes one reference.
It does not traverse the linked list.
Time complexity = O(1)
TOTAL TIME COMPLEXITY:
O(N) + O(N) + O(1)
O(N)
IMPORTANT:
We do not use nested loops.
We traverse the linked list using two separate loops.
Therefore, the algorithm is linear, not quadratic.
9. SPACE COMPLEXITY
--------------------------------------------------------
O(1)
We create:
1. dummy
2. front
3. back
We also use:
1. n
2. The loop variable _
These are a fixed number of variables.
We do not create another list.
We do not create an array containing the linked list nodes.
The additional memory does not grow with N.
Therefore:
SPACE COMPLEXITY = O(1)
IMPORTANT:
The dummy node is only one extra node.
It uses constant additional space.
10. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: ONE NODE
Input:
head = [1]
n = 1
Expected:
[]
Reason:
The only node is removed.
The dummy node's next becomes None.
EDGE CASE 2: REMOVE THE HEAD
Input:
head = [1, 2, 3]
n = 3
Expected:
[2, 3]
Reason:
The target is the first node.
The dummy node allows us to remove it without a separate special case.
EDGE CASE 3: REMOVE THE LAST NODE
Input:
head = [1, 2, 3]
n = 1
Expected:
[1, 2]
Reason:
The target is node 3.
Back stops at node 2.
Node 2 now points to None.
EDGE CASE 4: TWO NODES
Input:
head = [1, 2]
n = 1
Expected:
[1]
Reason:
The last node is removed.
EDGE CASE 5: REMOVE THE FIRST NODE FROM TWO NODES
Input:
head = [1, 2]
n = 2
Expected:
[2]
Reason:
The first node is removed.
The returned head is node 2.
EDGE CASE 6: REMOVE A MIDDLE NODE
Input:
head = [1, 2, 3, 4, 5]
n = 3
Expected:
[1, 2, 4, 5]
Reason:
The 3rd node from the end is node 3.
EDGE CASE 7: EMPTY LIST
Input:
head = []
n = 0
Expected:
[]
IMPORTANT:
The standard LeetCode problem guarantees a valid linked list and valid n.
The solution assumes:
1 <= n <= length of linked list.
An empty list with n = 0 is outside the normal problem constraints.
11. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Input:
head = [1, 2, 3, 4, 5]
n = 2
Expected:
[1, 2, 3, 5]
Test 2:
Input:
head = [1]
n = 1
Expected:
[]
Test 3:
Input:
head = [1, 2]
n = 1
Expected:
[1]
Test 4:
Input:
head = [1, 2]
n = 2
Expected:
[2]
Test 5:
Input:
head = [1, 2, 3]
n = 1
Expected:
[1, 2]
Test 6:
Input:
head = [1, 2, 3]
n = 3
Expected:
[2, 3]
Test 7:
Input:
head = [1, 2, 3, 4, 5]
n = 3
Expected:
[1, 2, 4, 5]
Test 8:
Input:
head = [1, 2, 3, 4, 5]
n = 5
Expected:
[2, 3, 4, 5]
Test 9:
Input:
head = [10, 20, 30, 40]
n = 2
Expected:
[10, 20, 40]
Test 10:
Input:
head = [7, 8, 9, 10, 11, 12]
n = 4
Expected:
[7, 8, 10, 11, 12]
========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand the Remove Nth Node From End problem.
[ ] I understand how linked list nodes connect.
[ ] I understand what head represents.
[ ] I understand what a dummy node is.
[ ] I understand why the dummy node is placed before head.
[ ] I understand why we initialize front and back at dummy.
[ ] I understand what a pointer/reference means in Python.
[ ] I understand how front = front.next moves forward.
[ ] I understand why we move front n + 1 steps.
[ ] I understand why the two pointers maintain a fixed distance.
[ ] I understand why both pointers move together.
[ ] I understand why back stops before the target.
[ ] I understand what back.next represents.
[ ] I understand what back.next.next represents.
[ ] I understand how back.next = back.next.next removes a node.
[ ] I understand why we do not need to physically destroy the node.
[ ] I understand why we return dummy.next instead of head.
[ ] I understand how the dummy node handles removing the head.
[ ] I understand how the algorithm handles removing the last node.
[ ] I understand the complete dry run.
[ ] I understand why the time complexity is O(N).
[ ] I understand why the space complexity is O(1).
[ ] I can write this solution without looking.
========================================================
"""
# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------
def create_linked_list(values):
    dummy = ListNode(0)
    current = dummy
    for value in values:
        current.next = ListNode(value)
        current = current.next
    return dummy.next

def linked_list_to_list(head):
    values = []
    current = head
    while current is not None:
        values.append(current.val)
        current = current.next
    return values

solution = Solution()
test_cases = [
    ([1, 2, 3, 4, 5], 2, [1, 2, 3, 5]),
    ([1], 1, []),
    ([1, 2], 1, [1]),
    ([1, 2], 2, [2]),
    ([1, 2, 3], 1, [1, 2]),
    ([1, 2, 3], 3, [2, 3]),
    ([1, 2, 3, 4, 5], 3, [1, 2, 4, 5]),
    ([1, 2, 3, 4, 5], 5, [2, 3, 4, 5]),
    ([10, 20, 30, 40], 2, [10, 20, 40]),
    ([7, 8, 9, 10, 11, 12], 4, [7, 8, 10, 11, 12])
]
passed = 0
print("REMOVE NTH NODE FROM END - TEST RESULTS")
print("----------------------------------------------")
for values, n, expected in test_cases:
    head = create_linked_list(values)
    result_head = solution.removeNthFromEnd(head, n)
    result = linked_list_to_list(result_head)
    print("Input:", values, "| n =", n)
    print("Expected:", expected)
    print("Actual:", result)
    if result == expected:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("----------------------------------------------")
print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")