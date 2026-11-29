"""
========================================================
PROBLEM: MERGE TWO SORTED LISTS
TOPIC: LINKED LIST
APPROACH: TWO POINTERS + DUMMY NODE
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given the heads of two sorted linked lists, list1 and list2, merge them into one sorted linked list.
The merged list must be created by connecting the existing nodes together.
Return the head of the merged linked list.
IMPORTANT:
Both input lists are already sorted in ascending order.
We do not need to sort them again.
We compare the current nodes of both lists and connect the smaller node to the merged list.
EXAMPLE 1:
Input:
list1 = [1, 2, 4]
list2 = [1, 3, 4]
Output:
[1, 1, 2, 3, 4, 4]
EXAMPLE 2:
Input:
list1 = [1]
list2 = [1]
Output:
[1, 1]
EXAMPLE 3:
Input:
list1 = []
list2 = []
Output:
[]
2. MY APPROACH: TWO POINTERS + DUMMY NODE
--------------------------------------------------------
I use three main references:
1. DUMMY
2. MERGE
3. LIST1 AND LIST2
DUMMY:
A temporary starting node before the merged list.
It makes connecting the first node easier.
MERGE:
Points to the last node currently connected to the merged list.
LIST1 AND LIST2:
Point to the current nodes we are comparing.
MY STEPS:
1. Create a dummy node.
2. Set merge to dummy.
3. While both lists are not empty:
   a. Compare list1.val and list2.val.
   b. Connect the smaller node to merge.next.
   c. Move the pointer of the list whose node we selected.
   d. Move merge forward.
4. When one list becomes empty, attach the remaining list.
5. Return dummy.next.
IMPORTANT:
We do not create new nodes for the actual merged values.
We connect the existing nodes together.
3. PYTHON SOLUTION
--------------------------------------------------------
"""
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        dummy = ListNode(0)
        merge = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                merge.next = list1
                list1 = list1.next
            else:
                merge.next = list2
                list2 = list2.next
            merge = merge.next
        merge.next = list1 if list1 else list2
        return dummy.next
"""
4. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
class ListNode:
Creates a class representing one node in a linked list.
Each node contains:
val = The value stored inside the node.
next = A reference to the next node.
def __init__(self, val=0, next=None):
This is the constructor.
It runs when we create a new ListNode.
val=0:
The default node value is zero.
next=None:
By default, the node does not point to another node.
Example:
node = ListNode(5)
The node contains:
val = 5
next = None
class Solution:
Creates the class containing our solution.
def mergeTwoLists(self, list1, list2):
Creates the function that merges two linked lists.
list1:
The head of the first sorted linked list.
list2:
The head of the second sorted linked list.
ListNode | None:
Means the reference can point to a ListNode or be None.
None means the list is empty or we have reached its end.
-> ListNode | None:
Means the function returns the head of a linked list or None.
A. CREATE THE DUMMY NODE
--------------------------------------------------------
dummy = ListNode(0)
Creates a temporary node with value 0.
This node is not part of our final answer.
WHY DO WE USE A DUMMY NODE?
Without a dummy node, we would need special logic to decide which node becomes the first node of the merged list.
The dummy gives us a fixed starting point.
Example:
dummy -> None
After connecting the first node:
dummy -> 1 -> None
We return dummy.next because the dummy itself must not appear in the answer.
IMPORTANT:
The value 0 is not important.
We could use another value.
The dummy node is only used to make connecting nodes easier.
B. CREATE THE MERGE POINTER
--------------------------------------------------------
merge = dummy
merge points to the dummy node initially.
It will always point to the last node in our merged list.
At the beginning:
dummy -> None
merge points to dummy.
After adding a node:
dummy -> 1 -> None
merge points to node 1.
After adding another node:
dummy -> 1 -> 2 -> None
merge points to node 2.
IMPORTANT:
merge moves forward as we build the merged list.
dummy does not move.
We keep dummy so we can return the beginning of the merged list.
C. CHECK WHETHER BOTH LISTS HAVE NODES
--------------------------------------------------------
while list1 and list2:
This loop continues while both list1 and list2 are not empty.
In Python:
None is False.
A valid ListNode reference is True.
Therefore:
while list1 and list2:
Means:
Continue as long as both lists have a current node to compare.
WHY?
We can compare values only when both current nodes exist.
If one list becomes empty, we cannot compare its value with the other list.
Example:
list1 = [1, 2, 4]
list2 = [1, 3, 4]
Both lists initially contain nodes.
The loop begins.
D. COMPARE THE CURRENT NODE VALUES
--------------------------------------------------------
if list1.val <= list2.val:
Checks whether the current value in list1 is smaller than or equal to the current value in list2.
Example:
list1.val = 1
list2.val = 3
Comparison:
1 <= 3
TRUE.
We select the node from list1.
WHY <= INSTEAD OF <?
When both values are equal, either node can be selected.
Using <= selects the node from list1 first.
The final list remains sorted.
E. CONNECT THE SMALLER NODE
--------------------------------------------------------
merge.next = list1
Connects the next position in the merged list to the current node from list1.
IMPORTANT:
We are not copying the value.
We are connecting the existing node.
Example:
list1:
1 -> 2 -> 4
list2:
1 -> 3 -> 4
merge points to dummy.
After:
merge.next = list1
The structure becomes:
dummy -> 1 -> 2 -> 4
The node with value 1 from list1 is now connected to the merged list.
F. MOVE THE SELECTED LIST POINTER
--------------------------------------------------------
list1 = list1.next
Moves list1 to its next node.
Why?
We already selected its current node.
We must move forward to the next node that has not been selected yet.
Example:
Before:
list1 = 1 -> 2 -> 4
After:
list1 = 2 -> 4
The node with value 1 has already been connected to the merged list.
We do not want to select it again.
IMPORTANT:
Moving list1 does not delete the node.
The node remains connected to the merged list.
We are only moving our reference to the next node.
G. THE ELSE CONDITION
--------------------------------------------------------
else:
Runs when list1.val is greater than list2.val.
This means list2 contains the smaller current value.
Example:
list1.val = 4
list2.val = 2
Comparison:
4 <= 2
FALSE.
We select the node from list2.
H. CONNECT THE NODE FROM LIST2
--------------------------------------------------------
merge.next = list2
Connects the current node from list2 to the merged list.
Example:
list2:
2 -> 3 -> 4
After connecting:
merged list ends with node 2.
I. MOVE LIST2 FORWARD
--------------------------------------------------------
list2 = list2.next
Moves list2 to the next node.
We have already selected and connected its previous node.
Example:
Before:
list2 = 2 -> 3 -> 4
After:
list2 = 3 -> 4
J. MOVE THE MERGE POINTER
--------------------------------------------------------
merge = merge.next
Moves merge to the node we just connected.
WHY?
merge must always point to the last node in the merged list.
We need to connect the next selected node after this node.
Example:
Before:
dummy -> 1 -> None
merge points to node 1.
After selecting another node:
dummy -> 1 -> 2 -> None
merge moves to node 2.
Now the next node should be connected after node 2.
IMPORTANT:
We move merge after connecting the selected node.
K. ATTACH THE REMAINING LIST
--------------------------------------------------------
merge.next = list1 if list1 else list2
This is a Python conditional expression.
It selects whichever list is still not empty.
If list1 is not empty:
merge.next = list1
Otherwise:
merge.next = list2
WHY CAN WE ATTACH THE REMAINING LIST DIRECTLY?
Because both input lists are already sorted.
The remaining nodes in either list are already in ascending order.
Also, every remaining value is greater than or equal to the last node we selected.
Therefore, we do not need to compare or process the remaining nodes individually.
Example:
Merged list:
1 -> 1 -> 2 -> 3
Remaining list:
4 -> 4
We simply connect:
3 -> 4 -> 4
IMPORTANT:
This line handles both situations:
1. list1 still has nodes.
2. list2 still has nodes.
If both lists are empty:
list1 is None
list2 is None
The expression selects None.
Therefore:
merge.next = None
L. RETURN THE HEAD OF THE MERGED LIST
--------------------------------------------------------
return dummy.next
dummy is the temporary node.
We do not want to return dummy itself.
dummy.next points to the first actual node in the merged list.
Example:
dummy -> 1 -> 1 -> 2 -> 3 -> 4 -> 4
Returning:
dummy.next
Returns the node containing the first 1.
The final result is:
[1, 1, 2, 3, 4, 4]
5. COMPLETE DRY RUN: EXAMPLE 1
--------------------------------------------------------
Input:
list1 = [1, 2, 4]
list2 = [1, 3, 4]
INITIAL STATE:
dummy -> None
merge = dummy
list1 = 1 -> 2 -> 4
list2 = 1 -> 3 -> 4
ITERATION 1:
Compare:
list1.val = 1
list2.val = 1
1 <= 1
TRUE.
Select list1's node.
Connect:
merge.next = list1
Move list1:
list1 = 2 -> 4
Move merge:
merge points to the first node with value 1.
Current merged list:
dummy -> 1
ITERATION 2:
Compare:
list1.val = 2
list2.val = 1
2 <= 1
FALSE.
Select list2's node.
Connect:
merge.next = list2
Move list2:
list2 = 3 -> 4
Move merge:
merge points to the second node with value 1.
Current merged list:
dummy -> 1 -> 1
ITERATION 3:
Compare:
list1.val = 2
list2.val = 3
2 <= 3
TRUE.
Select list1's node.
Move list1:
list1 = 4
Move merge:
merge points to node 2.
Current merged list:
dummy -> 1 -> 1 -> 2
ITERATION 4:
Compare:
list1.val = 4
list2.val = 3
4 <= 3
FALSE.
Select list2's node.
Move list2:
list2 = 4
Move merge:
merge points to node 3.
Current merged list:
dummy -> 1 -> 1 -> 2 -> 3
ITERATION 5:
Compare:
list1.val = 4
list2.val = 4
4 <= 4
TRUE.
Select list1's node.
Move list1:
list1 = None
Move merge:
merge points to the selected node with value 4.
Current merged list:
dummy -> 1 -> 1 -> 2 -> 3 -> 4
THE WHILE LOOP STOPS:
list1 is None.
We cannot compare two current values anymore.
ATTACH THE REMAINING LIST:
list1 = None
list2 = 4
Therefore:
merge.next = list2
Final merged list:
dummy -> 1 -> 1 -> 2 -> 3 -> 4 -> 4
RETURN:
dummy.next
Result:
[1, 1, 2, 3, 4, 4]
6. DRY RUN: EXAMPLE 2
--------------------------------------------------------
Input:
list1 = [1]
list2 = [1]
INITIAL:
dummy -> None
merge = dummy
list1 = 1
list2 = 1
COMPARE:
1 <= 1
TRUE.
Select list1.
Connect:
dummy -> 1
Move list1:
list1 = None
Move merge:
merge points to node 1.
THE WHILE LOOP STOPS:
list1 is None.
ATTACH REMAINING LIST:
list2 = 1
Connect:
merge.next = list2
Final:
dummy -> 1 -> 1
RETURN:
dummy.next
Result:
[1, 1]
7. WHY THE DUMMY NODE IS IMPORTANT
--------------------------------------------------------
Without a dummy node, we would need to handle the first selected node differently.
We would need to:
1. Check which list has the smaller first value.
2. Set that node as the head of the merged list.
3. Initialize merge to that head.
4. Handle all later nodes separately.
The dummy node makes this easier.
We always connect new nodes using:
merge.next = selectedNode
We do not need special logic for the first node.
The dummy node is temporary.
It is not returned.
8. WHY THIS IS A TWO-POINTER APPROACH
--------------------------------------------------------
We have two pointers:
list1
list2
They point to the current nodes we are comparing.
At every iteration:
1. Compare their values.
2. Select the smaller node.
3. Connect it to the merged list.
4. Move the selected pointer forward.
We also have merge, which tracks the end of our merged list.
Therefore, the algorithm uses two input pointers and one building pointer.
9. TIME COMPLEXITY
--------------------------------------------------------
O(N + M)
Where:
N = Number of nodes in list1.
M = Number of nodes in list2.
WHY?
Each iteration selects one node from either list.
The selected pointer moves forward.
A node is never selected twice.
The while loop continues until one list becomes empty.
In the worst case, we process almost all nodes from both lists inside the while loop.
Then we attach the remaining nodes directly.
The remaining nodes do not require individual comparisons.
Therefore:
TIME COMPLEXITY = O(N + M)
Example:
list1 contains 3 nodes.
list2 contains 4 nodes.
The merged list contains 7 nodes.
We perform at most 6 comparisons before one list becomes empty.
The remaining node or nodes are attached directly.
The total work grows linearly with the combined number of nodes.
10. SPACE COMPLEXITY
--------------------------------------------------------
O(1) AUXILIARY SPACE
WHY?
We create only one dummy node.
We use a few references:
dummy
merge
list1
list2
These references use constant extra memory.
We do not create another list containing copies of all values.
We connect the existing nodes together.
Therefore:
AUXILIARY SPACE = O(1)
IMPORTANT:
The merged list contains N + M nodes.
But those nodes already existed in the two original lists.
We are reusing them.
We are not creating N + M new nodes.
Therefore, the additional memory used by the algorithm is constant.
SPACE COMPLEXITY = O(1)
11. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: BOTH LISTS EMPTY
Input:
list1 = []
list2 = []
Expected:
[]
Reason:
Both pointers are None.
The while loop never runs.
merge.next = None
dummy.next = None
The function returns None.
EDGE CASE 2: LIST1 EMPTY
Input:
list1 = []
list2 = [1, 2, 3]
Expected:
[1, 2, 3]
Reason:
The while loop never runs.
The remaining list2 is attached directly.
EDGE CASE 3: LIST2 EMPTY
Input:
list1 = [1, 2, 3]
list2 = []
Expected:
[1, 2, 3]
Reason:
The remaining list1 is attached directly.
EDGE CASE 4: BOTH LISTS HAVE ONE NODE
Input:
list1 = [1]
list2 = [1]
Expected:
[1, 1]
Reason:
The values are equal.
We select list1 first because we use <=.
Then list2 is attached.
EDGE CASE 5: ALL VALUES EQUAL
Input:
list1 = [2, 2, 2]
list2 = [2, 2]
Expected:
[2, 2, 2, 2, 2]
Reason:
Every comparison is equal.
The algorithm still connects every node.
EDGE CASE 6: LIST1 IS SMALLER
Input:
list1 = [1, 2, 3]
list2 = [4, 5, 6]
Expected:
[1, 2, 3, 4, 5, 6]
Reason:
list1 nodes are selected first.
When list1 becomes empty, list2 is attached.
EDGE CASE 7: LIST2 IS SMALLER
Input:
list1 = [4, 5, 6]
list2 = [1, 2, 3]
Expected:
[1, 2, 3, 4, 5, 6]
Reason:
list2 nodes are selected first.
When list2 becomes empty, list1 is attached.
EDGE CASE 8: NEGATIVE VALUES
Input:
list1 = [-5, -1, 3]
list2 = [-4, 0, 4]
Expected:
[-5, -4, -1, 0, 3, 4]
Reason:
The algorithm compares values normally.
Negative values do not change the logic.
EDGE CASE 9: DIFFERENT LENGTHS
Input:
list1 = [1, 3]
list2 = [2, 4, 5, 6, 7]
Expected:
[1, 2, 3, 4, 5, 6, 7]
Reason:
After list1 becomes empty, all remaining nodes of list2 are attached.
EDGE CASE 10: DUPLICATE VALUES AT DIFFERENT POSITIONS
Input:
list1 = [1, 2, 2, 5]
list2 = [1, 2, 3, 5]
Expected:
[1, 1, 2, 2, 2, 3, 5, 5]
Reason:
The algorithm handles duplicates because it selects the smaller or equal value each time.
12. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Input:
list1 = [1, 2, 4]
list2 = [1, 3, 4]
Expected:
[1, 1, 2, 3, 4, 4]
Test 2:
Input:
list1 = [1]
list2 = [1]
Expected:
[1, 1]
Test 3:
Input:
list1 = []
list2 = []
Expected:
[]
Test 4:
Input:
list1 = []
list2 = [1, 2, 3]
Expected:
[1, 2, 3]
Test 5:
Input:
list1 = [1, 2, 3]
list2 = []
Expected:
[1, 2, 3]
Test 6:
Input:
list1 = [1, 2, 3]
list2 = [4, 5, 6]
Expected:
[1, 2, 3, 4, 5, 6]
Test 7:
Input:
list1 = [4, 5, 6]
list2 = [1, 2, 3]
Expected:
[1, 2, 3, 4, 5, 6]
Test 8:
Input:
list1 = [-5, -1, 3]
list2 = [-4, 0, 4]
Expected:
[-5, -4, -1, 0, 3, 4]
Test 9:
Input:
list1 = [2, 2, 2]
list2 = [2, 2]
Expected:
[2, 2, 2, 2, 2]
Test 10:
Input:
list1 = [1, 3]
list2 = [2, 4, 5, 6, 7]
Expected:
[1, 2, 3, 4, 5, 6, 7]
Test 11:
Input:
list1 = [1, 2, 2, 5]
list2 = [1, 2, 3, 5]
Expected:
[1, 1, 2, 2, 2, 3, 5, 5]
Test 12:
Input:
list1 = [0]
list2 = [-1]
Expected:
[-1, 0]
========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand the Merge Two Sorted Lists problem.
[ ] I understand what a linked list is.
[ ] I understand what a ListNode is.
[ ] I understand what val stores.
[ ] I understand what next stores.
[ ] I understand what None means.
[ ] I understand why both input lists are already sorted.
[ ] I understand why we compare the current node values.
[ ] I understand why we select the smaller value.
[ ] I understand why we use <= for equal values.
[ ] I understand what a dummy node is.
[ ] I understand why the dummy node simplifies the code.
[ ] I understand why dummy is not returned.
[ ] I understand what merge points to.
[ ] I understand why merge points to the last node.
[ ] I understand what merge.next means.
[ ] I understand why we connect existing nodes.
[ ] I understand why we do not create new nodes for every value.
[ ] I understand what while list1 and list2 means.
[ ] I understand why the loop stops when either list is empty.
[ ] I understand how list1.val accesses a node's value.
[ ] I understand how list1.next moves to the next node.
[ ] I understand why we move the pointer after selecting a node.
[ ] I understand why merge moves forward after connecting a node.
[ ] I understand why the remaining list can be attached directly.
[ ] I understand the conditional expression used to attach the remaining list.
[ ] I understand why dummy.next is the final head.
[ ] I understand the complete dry run.
[ ] I understand why time complexity is O(N + M).
[ ] I understand why auxiliary space complexity is O(1).
[ ] I can write the solution without looking.
========================================================
"""
# ------------------------------------------------------
# TESTING THE SOLUTION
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
    while head:
        result.append(head.val)
        head = head.next
    return result

solution = Solution()
test_cases = [
    ([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),
    ([1], [1], [1, 1]),
    ([], [], []),
    ([], [1, 2, 3], [1, 2, 3]),
    ([1, 2, 3], [], [1, 2, 3]),
    ([1, 2, 3], [4, 5, 6], [1, 2, 3, 4, 5, 6]),
    ([4, 5, 6], [1, 2, 3], [1, 2, 3, 4, 5, 6]),
    ([-5, -1, 3], [-4, 0, 4], [-5, -4, -1, 0, 3, 4]),
    ([2, 2, 2], [2, 2], [2, 2, 2, 2, 2]),
    ([1, 3], [2, 4, 5, 6, 7], [1, 2, 3, 4, 5, 6, 7]),
    ([1, 2, 2, 5], [1, 2, 3, 5], [1, 1, 2, 2, 2, 3, 5, 5]),
    ([0], [-1], [-1, 0])
]
passed = 0
print("MERGE TWO SORTED LISTS - TEST RESULTS")
print("----------------------------------------------")
for values1, values2, expected in test_cases:
    list1 = build_linked_list(values1)
    list2 = build_linked_list(values2)
    result = solution.mergeTwoLists(list1, list2)
    actual = linked_list_to_list(result)
    print("List1:", values1)
    print("List2:", values2)
    print("Expected:", expected)
    print("Actual:", actual)
    if actual == expected:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("----------------------------------------------")
print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")