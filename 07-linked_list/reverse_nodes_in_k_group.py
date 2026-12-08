"""
========================================================
PROBLEM: REVERSE NODES IN K-GROUP
TOPIC: LINKED LIST + POINTER MANIPULATION
APPROACH: ITERATIVE GROUP REVERSAL
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given the head of a singly linked list, reverse the nodes
of the list k at a time and return the modified list.
The input contains:
head:
The first node of the linked list.
k:
The number of nodes that must be reversed in each group.
IMPORTANT RULES:
1. k is a positive integer.
2. k is less than or equal to the number of nodes.
3. Reverse exactly k nodes at a time.
4. If fewer than k nodes remain at the end, leave them unchanged.
5. Do not change the values stored inside the nodes.
6. Change the actual next pointers to rearrange the nodes.
In simple words:
Take the linked list.
Divide it into groups of k nodes.
Reverse every complete group.
Do not reverse an incomplete final group.
Example:
Input:
head = [1, 2, 3, 4, 5]
k = 2
Output:
[2, 1, 4, 3, 5]
Explanation:
Original:
1 -> 2 -> 3 -> 4 -> 5
Group 1:
1 -> 2
Reverse group 1:
2 -> 1
Group 2:
3 -> 4
Reverse group 2:
4 -> 3
Remaining node:
5
There is only one remaining node.
It is fewer than k = 2.
Therefore, it stays unchanged.
Final:
2 -> 1 -> 4 -> 3 -> 5
IMPORTANT:
We do not change:
1.val
2.val
3.val
4.val
5.val
We only change the next references connecting the nodes.
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
EXAMPLE 1: K EQUALS TWO
Input:
head = [1, 2, 3, 4, 5]
k = 2
Output:
[2, 1, 4, 3, 5]
Explanation:
Original:
1 -> 2 -> 3 -> 4 -> 5
Divide into groups:
[1, 2] [3, 4] [5]
Reverse complete groups:
[2, 1] [4, 3] [5]
Final:
2 -> 1 -> 4 -> 3 -> 5
EXAMPLE 2: K EQUALS THREE
Input:
head = [1, 2, 3, 4, 5]
k = 3
Output:
[3, 2, 1, 4, 5]
Explanation:
Original:
1 -> 2 -> 3 -> 4 -> 5
Groups:
[1, 2, 3] [4, 5]
The first group contains exactly three nodes.
Reverse it:
3 -> 2 -> 1
The second group contains only two nodes.
k = 3.
Two is less than three.
Leave 4 -> 5 unchanged.
Final:
3 -> 2 -> 1 -> 4 -> 5
EXAMPLE 3: K EQUALS ONE
Input:
head = [1, 2, 3, 4]
k = 1
Output:
[1, 2, 3, 4]
Explanation:
Every group contains one node.
Reversing one node does not change its position.
The linked list remains the same.
EXAMPLE 4: K EQUALS THE LIST LENGTH
Input:
head = [1, 2, 3, 4]
k = 4
Output:
[4, 3, 2, 1]
Explanation:
All four nodes form one complete group.
Reverse the entire linked list.
EXAMPLE 5: NO INCOMPLETE GROUP
Input:
head = [1, 2, 3, 4, 5, 6]
k = 3
Output:
[3, 2, 1, 6, 5, 4]
Explanation:
Groups:
[1, 2, 3] [4, 5, 6]
Both groups contain exactly three nodes.
Both groups are reversed.
3. MY APPROACH: ITERATIVE GROUP REVERSAL
--------------------------------------------------------
I use ONE main algorithm with TWO important stages.
STAGE 1:
Check whether a complete group of k nodes exists.
STAGE 2:
Reverse the complete group and connect it to the result.
We repeat these stages until no complete group remains.
WHY MUST WE CHECK THE GROUP FIRST?
--------------------------------------------------------
Imagine:
1 -> 2 -> 3 -> 4 -> 5
k = 3
We must reverse:
1 -> 2 -> 3
But we must not reverse:
4 -> 5
If we reverse nodes before checking how many nodes exist,
we could accidentally reverse an incomplete final group.
Therefore:
First count or inspect k nodes.
Only reverse when all k nodes exist.
THE MAIN POINTERS:
--------------------------------------------------------
The Java solution uses these important variables:
ptr
ktail
newHead
head
We preserve the same algorithm and variable roles in Python.
A. head
--------------------------------------------------------
head points to the first node of the current group.
Initially:
head
 |
 v
1 -> 2 -> 3 -> 4 -> 5
For k = 2:
The current group is:
1 -> 2
After processing this group:
head moves to:
3 -> 4 -> 5
Therefore:
head always identifies the beginning of the group
that we are currently processing.
B. ptr
--------------------------------------------------------
ptr checks whether k nodes are available.
At the beginning of a group:
ptr = head
Then ptr moves forward one node at a time.
For:
1 -> 2 -> 3 -> 4 -> 5
k = 2
Start:
ptr -> 1
After one movement:
ptr -> 2
After two movements:
ptr -> 3
Now ptr points to the first node AFTER the group.
This is important:
We save the next group's beginning before reversing
the current group.
C. ktail
--------------------------------------------------------
ktail means:
The tail of the previously reversed group.
Initially:
ktail = None
Why?
No group has been reversed yet.
After reversing:
1 -> 2
The group becomes:
2 -> 1
The original head node 1 is now the tail.
Therefore:
ktail = head
For the next group, we connect:
ktail.next = revHead
This connects the previous reversed group to the
newly reversed group.
D. newHead
--------------------------------------------------------
newHead stores the beginning of the final linked list.
Initially:
newHead = None
After reversing the first group:
1 -> 2
becomes:
2 -> 1
The final linked list must begin at node 2.
Therefore:
newHead = revHead
We keep this reference because head will move forward
as we process later groups.
E. revHead
--------------------------------------------------------
revHead is the first node of the group after reversal.
Example:
Before:
1 -> 2
After:
2 -> 1
revHead points to node 2.
F. nextNode
--------------------------------------------------------
nextNode temporarily saves the next node during reversal.
This is necessary because we are about to change:
ptr.next
If we do not save the original next node first,
we can lose access to the rest of the group.
4. UNDERSTANDING THE SINGLY LINKED LIST
--------------------------------------------------------
A linked list is a collection of nodes connected together.
Each node stores:
1. A value.
2. A reference to the next node.
Example:
1 -> 2 -> 3 -> None
Node 1:
val = 1
next points to node 2.
Node 2:
val = 2
next points to node 3.
Node 3:
val = 3
next = None
WHAT DOES None MEAN?
--------------------------------------------------------
None means that the reference does not point to another node.
The last node has:
next = None
This tells us that the linked list has ended.
WHAT IS A POINTER IN PYTHON?
--------------------------------------------------------
In this problem, variables such as:
head
ptr
ktail
newHead
do not contain copies of linked-list nodes.
They hold references to existing node objects.
Example:
ptr = head
This makes ptr refer to the same node as head.
It does not create a new node.
It does not copy the linked list.
If we change:
ptr.next
We change the next reference stored inside that actual node.
IMPORTANT:
Python variables refer to objects.
Several variables can refer to the same node.
5. PYTHON SOLUTION
--------------------------------------------------------
"""
# Create one object for every linked-list node.
class ListNode:
    def __init__(self, val=0, next=None):
        # Store the value inside this node.
        self.val = val
        # Store a reference to the next node.
        self.next = next
class Solution:
    def reverseKGroup(self, head, k):
        # ptr checks whether a complete group exists.
        ptr = head
        # ktail stores the tail of the previous reversed group.
        ktail = None
        # newHead stores the beginning of the final linked list.
        newHead = None
        # Continue while ptr indicates that nodes remain to inspect.
        while ptr is not None:
            # Start counting nodes in the current group.
            count = 0
            # Start checking from the current group's first node.
            ptr = head
            # Move forward at most k nodes.
            while count < k and ptr is not None:
                # Move ptr to the next node.
                ptr = ptr.next
                # Record that one node has been checked.
                count += 1
            # Reverse only when a complete group of k nodes exists.
            if count == k:
                # Reverse exactly k nodes and receive the new group head.
                revHead = self.reverseLinkedList(head, k)
                # The first reversed group establishes the final head.
                if newHead is None:
                    newHead = revHead
                # Connect the previous group's tail to this group's head.
                if ktail is not None:
                    ktail.next = revHead
                # The original group head is now this group's tail.
                ktail = head
                # ptr already points to the first node of the next group.
                head = ptr
        # Connect the final reversed group to any remaining nodes.
        if ktail is not None:
            ktail.next = head
        # Return the new head if a group was reversed.
        # Otherwise, return the original head.
        return newHead if newHead is not None else head
    def reverseLinkedList(self, head, k):
        # newHead will become the first node of the reversed group.
        newHead = None
        # ptr starts at the first node of the group.
        ptr = head
        # Reverse exactly k nodes.
        while k > 0:
            # Save the original next node before changing the link.
            nextNode = ptr.next
            # Make the current node point to the reversed part.
            ptr.next = newHead
            # The current node becomes the new beginning.
            newHead = ptr
            # Continue using the next node saved earlier.
            ptr = nextNode
            # One node has now been reversed.
            k -= 1
        # Return the first node of the reversed group.
        return newHead
"""
6. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
A. CREATE THE LIST NODE CLASS
--------------------------------------------------------
class ListNode:
Creates a class called ListNode.
A ListNode object represents one node in the linked list.
Example:
node = ListNode(10)
This creates one node whose value is 10.
def __init__(self, val=0, next=None):
This is the constructor.
Python automatically calls __init__ when we create a node.
Example:
node = ListNode(10)
Python calls:
__init__(node, 10)
self:
Refers to the current node object.
val=0:
The value stored in the node.
If no value is supplied, the default is 0.
next=None:
The reference to the next node.
If no next node is supplied, it starts as None.
self.val = val
Stores the supplied value inside the node.
Example:
node = ListNode(10)
Then:
node.val = 10
self.next = next
Stores the reference to the next node.
Initially:
node.next = None
If we create:
node2 = ListNode(20)
node1 = ListNode(10, node2)
Then:
node1.val = 10
node1.next points to node2.
The structure is:
10 -> 20 -> None
IMPORTANT:
We do not change node.val during this problem.
We only change node.next.
B. CREATE THE SOLUTION CLASS
--------------------------------------------------------
class Solution:
Creates the class that contains the algorithm.
The class has two methods:
reverseKGroup()
reverseLinkedList()
reverseKGroup():
Controls the groups and connects them.
reverseLinkedList():
Reverses exactly k nodes.
WHY DO WE USE A HELPER METHOD?
--------------------------------------------------------
The main function has two different responsibilities.
First:
Check whether a complete group exists.
Second:
Reverse that group.
We place the reversal logic inside a separate method.
This keeps the main method easier to understand.
C. UNDERSTAND THE MAIN FUNCTION
--------------------------------------------------------
def reverseKGroup(self, head, k):
Defines the main method.
Inputs:
self:
The current Solution object.
head:
The first node of the linked list.
k:
The number of nodes in each group.
Example:
head = 1 -> 2 -> 3 -> 4 -> 5
k = 2
Expected:
2 -> 1 -> 4 -> 3 -> 5
WHY DOES THE METHOD RECEIVE head AND k?
--------------------------------------------------------
The algorithm needs to know:
1. Where the linked list begins.
2. How many nodes should be reversed together.
The head gives us access to the linked list.
The value k defines each group size.
D. INITIALIZE ptr
--------------------------------------------------------
ptr = head
Makes ptr refer to the same node as head.
Example:
head -> 1 -> 2 -> 3 -> 4
ptr  -> 1
Both variables refer to node 1.
IMPORTANT:
This does not create a second linked list.
WHY DO WE NEED ptr?
--------------------------------------------------------
We need to inspect the current group before reversing it.
ptr moves through the list.
It checks whether at least k nodes are available.
We use a separate pointer because head must remain
at the beginning of the current group until we reverse it.
E. INITIALIZE ktail
--------------------------------------------------------
ktail = None
ktail stores the tail of the previous reversed group.
At the beginning:
No group has been reversed.
Therefore:
ktail = None
Example:
Before processing any group:
1 -> 2 -> 3 -> 4
There is no previous reversed group.
After reversing the first group:
1 -> 2
becomes:
2 -> 1
The original head node 1 is now the tail.
Then:
ktail = head
WHY DO WE NEED ktail?
--------------------------------------------------------
Every reversed group must connect to the next reversed group.
Example:
First group:
2 -> 1
Second group after reversal:
4 -> 3
We need:
2 -> 1 -> 4 -> 3
Node 1 is the tail of the first group.
Therefore:
ktail.next = revHead
This connects node 1 to node 4.
Without ktail, we would lose the connection between groups.
F. INITIALIZE newHead
--------------------------------------------------------
newHead = None
newHead stores the beginning of the final linked list.
Why do we need it?
The original head is not necessarily the final head.
Example:
Original:
1 -> 2 -> 3 -> 4
k = 2
After reversing the first group:
2 -> 1
The final linked list must begin at node 2.
Therefore:
newHead = revHead
We must preserve node 2 as the final head.
IMPORTANT:
head will move to the next group.
newHead must remain at the beginning of the final result.
G. UNDERSTAND THE OUTER WHILE LOOP
--------------------------------------------------------
while ptr is not None:
This loop controls the processing of groups.
It continues while ptr is not None.
In this algorithm, ptr is set to head at the beginning
of each iteration.
If head points to a remaining node, ptr is not None.
If head is None, there are no nodes left.
Example:
1 -> 2 -> 3 -> 4
At the beginning:
ptr points to node 1.
After processing a group:
head moves to node 3.
The outer loop runs again.
ptr is reset to head.
It checks the next group.
When no nodes remain:
head = None
Then:
ptr = None
The outer loop stops.
WHY DO WE NEED AN OUTER LOOP?
--------------------------------------------------------
Because the linked list can contain many groups.
Example:
1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7
k = 2
We need to process:
Group 1: 1, 2
Group 2: 3, 4
Group 3: 5, 6
Remaining: 7
The outer loop processes one group at a time.
H. RESET count
--------------------------------------------------------
count = 0
We need to count how many nodes are available
in the current group.
At the beginning of each group:
count = 0
Why reset it?
Because each group must be checked independently.
Example:
The first group contains two nodes.
count reaches 2.
When we move to the second group, we must start again:
count = 0
If we did not reset count, the next group could be
incorrectly treated as complete.
I. RESET ptr TO head
--------------------------------------------------------
ptr = head
This places ptr at the first node of the current group.
Example:
head -> 3 -> 4 -> 5
After:
ptr = head
ptr also points to node 3.
We use ptr to inspect the next k nodes.
IMPORTANT:
We do not move head while counting.
We move only ptr.
WHY?
--------------------------------------------------------
head must remain at the first node of the group.
We need that original head later because it becomes
the tail after reversal.
J. UNDERSTAND THE INNER WHILE LOOP
--------------------------------------------------------
while count < k and ptr is not None:
This loop checks whether a complete group exists.
It has TWO conditions.
CONDITION 1:
count < k
We have not checked k nodes yet.
CONDITION 2:
ptr is not None
There is still a node available to inspect.
Both conditions must be True.
The loop stops when:
1. We have checked k nodes.
OR
2. The linked list ends before k nodes are checked.
WHY DO WE NEED BOTH CONDITIONS?
--------------------------------------------------------
Imagine:
1 -> 2 -> 3 -> 4 -> 5
k = 3
We can safely inspect three nodes.
But imagine:
1 -> 2
k = 3
There are only two nodes.
If we try to move beyond the last node without checking
for None, we will cause an error.
The condition:
ptr is not None
protects us from accessing next on None.
K. MOVE ptr FORWARD
--------------------------------------------------------
ptr = ptr.next
Moves ptr to the next node.
Example:
Before:
ptr -> 1 -> 2 -> 3
After:
ptr -> 2 -> 3
The current node is not deleted.
We only move the variable ptr to another node.
IMPORTANT:
ptr = ptr.next does not change the linked list.
It changes which node the variable ptr refers to.
L. INCREMENT count
--------------------------------------------------------
count += 1
This means:
count = count + 1
One node has now been checked.
Example:
Initial:
count = 0
After checking node 1:
count = 1
After checking node 2:
count = 2
After checking node 3:
count = 3
For k = 3:
count == k
We have found a complete group.
M. UNDERSTAND THE COMPLETE-GROUP CONDITION
--------------------------------------------------------
if count == k:
This condition decides whether we can reverse the group.
If:
count == k
There are exactly k nodes available.
We can reverse them.
If:
count < k
The list ended before we found k nodes.
We must leave those remaining nodes unchanged.
EXAMPLE:
1 -> 2 -> 3 -> 4 -> 5
k = 3
First group:
count = 3
Reverse it.
Second group:
4 -> 5
count = 2
Because:
2 != 3
Do not reverse this group.
IMPORTANT:
The incomplete group remains connected in its original order.
N. CALL reverseLinkedList
--------------------------------------------------------
revHead = self.reverseLinkedList(head, k)
Calls the helper method.
It passes:
head:
The beginning of the current group.
k:
The exact number of nodes to reverse.
The helper returns:
The first node of the reversed group.
Example:
Before:
head -> 1 -> 2 -> 3
k = 3
After helper execution:
revHead -> 3 -> 2 -> 1
IMPORTANT:
The helper changes the next references of the existing nodes.
It does not create new nodes.
WHY IS ptr NOT PASSED TO THE HELPER?
--------------------------------------------------------
ptr already points to the first node after the group.
The helper needs only:
1. The beginning of the group.
2. The number of nodes to reverse.
The main function keeps ptr so it can connect to the next group.
O. CHECK newHead
--------------------------------------------------------
if newHead is None:
This checks whether we have already reversed a group.
At the first group:
newHead = None
Therefore, the condition is True.
After the first group is reversed:
newHead receives revHead.
For later groups:
newHead is no longer None.
We must not replace it.
WHY?
--------------------------------------------------------
newHead must always point to the first node of the final list.
Example:
Original:
1 -> 2 -> 3 -> 4 -> 5 -> 6
k = 2
First reversed group:
2 -> 1
newHead points to 2.
Second reversed group:
4 -> 3
Third reversed group:
6 -> 5
The final list begins at node 2.
It must not change to node 4 or node 6.
P. SET newHead
--------------------------------------------------------
newHead = revHead
Stores the new beginning of the first reversed group.
Example:
revHead points to node 2.
After:
newHead points to node 2.
This reference is preserved until the function returns.
Q. CHECK ktail
--------------------------------------------------------
if ktail is not None:
Checks whether a previous reversed group exists.
For the first group:
ktail = None
There is no previous group to connect.
For the second and later groups:
ktail points to the previous group's tail.
We must connect that tail to the current group's new head.
R. CONNECT THE GROUPS
--------------------------------------------------------
ktail.next = revHead
This is one of the most important lines.
It connects:
Previous reversed group's tail
to
Current reversed group's head.
Example:
Previous group:
2 -> 1
Current reversed group:
4 -> 3
Before connection:
2 -> 1 -> None
4 -> 3 -> None
ktail points to node 1.
revHead points to node 4.
After:
ktail.next = revHead
The structure becomes:
2 -> 1 -> 4 -> 3
IMPORTANT:
This line does not copy nodes.
It changes the next reference of node 1.
WHY IS THIS O(1)?
--------------------------------------------------------
We already have a direct reference to ktail.
We already have a direct reference to revHead.
We update one next reference.
No search is required.
Time:
O(1)
S. UPDATE ktail
--------------------------------------------------------
ktail = head
This line is easy to misunderstand.
Before reversal:
head points to the first node of the current group.
After reversal:
That original first node becomes the last node.
Example:
Before:
head
 |
 v
1 -> 2 -> 3
After reversal:
3 -> 2 -> 1
The variable head still refers to node 1.
Node 1 is now the tail.
Therefore:
ktail = head
Now ktail points to the tail of the newly reversed group.
IMPORTANT:
We do not write:
ktail = revHead
Why?
revHead is the new beginning of the reversed group.
We need the ending node to connect the next group.
T. MOVE head TO THE NEXT GROUP
--------------------------------------------------------
head = ptr
Before reversal, ptr was moved k steps forward.
Therefore, ptr points to the first node after the current group.
Example:
1 -> 2 -> 3 -> 4 -> 5
k = 2
After checking two nodes:
ptr points to node 3.
We reverse:
1 -> 2
Then:
head = ptr
Now:
head points to node 3.
The next outer-loop iteration processes:
3 -> 4
IMPORTANT:
We saved the next group's beginning before reversing
the current group.
U. CONNECT THE REMAINING NODES
--------------------------------------------------------
if ktail is not None:
    ktail.next = head
This runs after the outer loop.
It connects the last reversed group to the remaining nodes.
Why is this necessary?
Example:
1 -> 2 -> 3 -> 4 -> 5
k = 2
After reversing the complete groups:
2 -> 1
4 -> 3
Node 5 is incomplete and must remain unchanged.
We need:
2 -> 1 -> 4 -> 3 -> 5
The last reversed group's tail is node 3.
head points to node 5.
Therefore:
ktail.next = head
connects node 3 to node 5.
WHAT IF THERE ARE NO REMAINING NODES?
--------------------------------------------------------
Example:
1 -> 2 -> 3 -> 4
k = 2
Both groups are complete.
After processing:
head = None
Then:
ktail.next = head
means:
ktail.next = None
This correctly marks the end of the final linked list.
V. RETURN THE CORRECT HEAD
--------------------------------------------------------
return newHead if newHead is not None else head
This is a Python conditional expression.
It means:
If newHead is not None, return newHead.
Otherwise, return head.
WHY DO WE NEED THIS?
--------------------------------------------------------
If at least one group was reversed:
newHead points to the beginning of the final result.
If no group was reversed:
The original list must be returned unchanged.
Under the stated problem constraint k is no greater
than the list length, at least one complete group exists.
However, the fallback also makes the method safe for
a shorter list or an empty list.
6. HELPER FUNCTION: reverseLinkedList
--------------------------------------------------------
def reverseLinkedList(self, head, k):
This helper reverses exactly k nodes.
It uses the standard iterative linked-list reversal method.
It does not decide which group should be reversed.
The main function has already checked that k nodes exist.
A. INITIALIZE newHead
--------------------------------------------------------
newHead = None
This variable represents the beginning of the reversed part.
Initially:
No nodes have been reversed.
Therefore:
newHead = None
B. INITIALIZE ptr
--------------------------------------------------------
ptr = head
ptr starts at the first node of the group.
Example:
head -> 1 -> 2 -> 3
ptr also points to node 1.
C. START THE REVERSAL LOOP
--------------------------------------------------------
while k > 0:
We must reverse exactly k nodes.
Each loop iteration reverses one node.
For k = 3:
Iteration 1 reverses node 1.
Iteration 2 reverses node 2.
Iteration 3 reverses node 3.
Then:
k = 0
The loop stops.
D. SAVE nextNode
--------------------------------------------------------
nextNode = ptr.next
This line is extremely important.
Before changing ptr.next, we save the original next node.
Example:
1 -> 2 -> 3
ptr points to node 1.
Therefore:
nextNode points to node 2.
WHY MUST WE SAVE IT FIRST?
--------------------------------------------------------
The next line will change:
ptr.next
If we change ptr.next before saving the original next node,
we can lose the connection to node 2.
The saved reference allows us to continue through the group.
E. REVERSE THE CURRENT POINTER
--------------------------------------------------------
ptr.next = newHead
Makes the current node point backward to the reversed part.
Initially:
newHead = None
ptr points to node 1.
Therefore:
node1.next = None
The first node becomes:
1 -> None
On the next iteration:
ptr points to node 2.
newHead points to node 1.
Then:
node2.next = node1
The structure becomes:
2 -> 1 -> None
This is how the direction of the links changes.
F. MOVE newHead
--------------------------------------------------------
newHead = ptr
The current node becomes the first node of the reversed part.
After reversing node 1:
newHead points to node 1.
After reversing node 2:
newHead points to node 2.
After reversing node 3:
newHead points to node 3.
At the end:
newHead is the first node of the reversed group.
G. MOVE ptr FORWARD
--------------------------------------------------------
ptr = nextNode
Move to the next original node.
We use nextNode because ptr.next has already been changed.
Example:
Before:
ptr points to node 1.
nextNode points to node 2.
After reversing node 1:
node1.next = None
Then:
ptr = nextNode
ptr points to node 2.
We can safely continue.
H. DECREASE k
--------------------------------------------------------
k -= 1
Means:
k = k - 1
One node has been reversed.
Example:
k = 3
After first iteration:
k = 2
After second iteration:
k = 1
After third iteration:
k = 0
The loop stops.
I. RETURN newHead
--------------------------------------------------------
return newHead
Returns the first node of the reversed group.
Example:
Original group:
1 -> 2 -> 3
Reversed group:
3 -> 2 -> 1
newHead points to node 3.
The helper returns node 3.
IMPORTANT:
The helper does not connect the group to the next group.
The main function performs that connection.
7. COMPLETE DRY RUN
--------------------------------------------------------
Input:
head = [1, 2, 3, 4, 5]
k = 2
INITIAL LINKED LIST:
--------------------------------------------------------
1 -> 2 -> 3 -> 4 -> 5 -> None
INITIAL VARIABLES:
--------------------------------------------------------
head = node 1
ptr = node 1
ktail = None
newHead = None
We will process one group at a time.
OPERATION 1: PROCESS GROUP 1
--------------------------------------------------------
Current group begins at:
head -> 1 -> 2 -> 3 -> 4 -> 5
STEP 1:
Enter the outer loop.
ptr is not None.
Therefore, continue.
STEP 2:
Reset count.
count = 0
STEP 3:
Reset ptr to head.
ptr -> 1
STEP 4:
Check the inner loop.
Condition:
count < k and ptr is not None
0 < 2 and ptr is not None
TRUE.
STEP 5:
Move ptr.
ptr = ptr.next
ptr now points to node 2.
Increase count:
count = 1
STEP 6:
Check again.
1 < 2 and ptr is not None
TRUE.
Move ptr:
ptr now points to node 3.
Increase count:
count = 2
STEP 7:
Check again.
2 < 2
FALSE.
The inner loop stops.
CURRENT POINTERS:
--------------------------------------------------------
head -> 1
ptr -> 3
count = 2
IMPORTANT:
ptr points to node 3.
Node 3 is the beginning of the next group.
We have found exactly two nodes:
1 and 2.
STEP 8:
Check:
count == k
2 == 2
TRUE.
Reverse the current group.
STEP 9:
Call:
reverseLinkedList(head, 2)
HELPER DRY RUN:
--------------------------------------------------------
Initial:
ptr -> 1
newHead = None
k = 2
HELPER ITERATION 1:
nextNode = ptr.next
nextNode points to node 2.
ptr.next = newHead
node 1 now points to None.
newHead = ptr
newHead points to node 1.
ptr = nextNode
ptr points to node 2.
k = 1
Current reversed part:
1 -> None
HELPER ITERATION 2:
nextNode = ptr.next
nextNode points to node 3.
ptr.next = newHead
node 2 now points to node 1.
newHead = ptr
newHead points to node 2.
ptr = nextNode
ptr points to node 3.
k = 0
The helper loop stops.
Helper returns:
revHead = node 2
Reversed group:
2 -> 1 -> None
STEP 10:
Check:
newHead is None
TRUE.
Set:
newHead = revHead
newHead points to node 2.
This is the beginning of the final result.
STEP 11:
Check:
ktail is not None
FALSE.
There is no previous group.
STEP 12:
Set:
ktail = head
head still refers to node 1.
Node 1 is now the tail of the reversed group.
Therefore:
ktail points to node 1.
STEP 13:
Set:
head = ptr
ptr points to node 3.
Therefore:
head points to node 3.
STATE AFTER GROUP 1:
--------------------------------------------------------
Reversed group:
2 -> 1
Remaining nodes:
3 -> 4 -> 5
newHead -> 2
ktail -> 1
head -> 3
OPERATION 2: PROCESS GROUP 2
--------------------------------------------------------
The outer loop continues.
STEP 1:
Reset count.
count = 0
STEP 2:
Reset ptr to head.
ptr -> 3
STEP 3:
First inner-loop iteration.
ptr moves:
3 -> 4
count = 1
STEP 4:
Second inner-loop iteration.
ptr moves:
4 -> 5
count = 2
The inner loop stops.
Now:
ptr points to node 5.
The complete group is:
3 -> 4
STEP 5:
Check:
count == k
2 == 2
TRUE.
Reverse:
3 -> 4
Helper result:
4 -> 3
revHead points to node 4.
STEP 6:
Check:
newHead is None
FALSE.
Why?
newHead already points to node 2.
We must preserve the beginning of the final list.
STEP 7:
Check:
ktail is not None
TRUE.
ktail points to node 1.
Execute:
ktail.next = revHead
Node 1 now points to node 4.
The combined list becomes:
2 -> 1 -> 4 -> 3
STEP 8:
Update ktail.
ktail = head
head still refers to node 3.
Node 3 is now the tail of the second reversed group.
Therefore:
ktail points to node 3.
STEP 9:
Move head.
head = ptr
ptr points to node 5.
Therefore:
head points to node 5.
STATE AFTER GROUP 2:
--------------------------------------------------------
Reversed groups:
2 -> 1 -> 4 -> 3
Remaining:
5
newHead -> 2
ktail -> 3
head -> 5
OPERATION 3: CHECK THE REMAINING GROUP
--------------------------------------------------------
The outer loop continues.
STEP 1:
Reset count.
count = 0
STEP 2:
Reset ptr to head.
ptr -> 5
STEP 3:
First inner-loop iteration.
ptr = ptr.next
ptr becomes None.
count = 1
STEP 4:
Check the inner loop.
count < k:
1 < 2
TRUE.
ptr is not None:
FALSE.
The combined condition is FALSE.
The inner loop stops.
STEP 5:
Check:
count == k
1 == 2
FALSE.
There are not enough nodes.
IMPORTANT:
We do not call reverseLinkedList.
Node 5 remains unchanged.
STEP 6:
No group reversal occurs.
The outer loop checks:
while ptr is not None
ptr is None.
The outer loop stops.
OPERATION 4: FINAL CONNECTION
--------------------------------------------------------
We now execute:
if ktail is not None:
    ktail.next = head
ktail points to node 3.
head points to node 5.
Therefore:
node3.next = node5
The final linked list is:
2 -> 1 -> 4 -> 3 -> 5 -> None
STEP 5:
Return the result.
newHead points to node 2.
Return:
newHead
FINAL OUTPUT:
--------------------------------------------------------
[2, 1, 4, 3, 5]
8. SECOND COMPLETE DRY RUN
--------------------------------------------------------
Input:
head = [1, 2, 3, 4, 5, 6, 7]
k = 3
Original:
1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7
GROUP 1:
--------------------------------------------------------
Check three nodes:
1, 2, 3
ptr moves to node 4.
Reverse:
1 -> 2 -> 3
Result:
3 -> 2 -> 1
Set:
newHead = node 3
ktail = node 1
head = node 4
GROUP 2:
--------------------------------------------------------
Check three nodes:
4, 5, 6
ptr moves to node 7.
Reverse:
4 -> 5 -> 6
Result:
6 -> 5 -> 4
Connect:
ktail.next = revHead
Node 1 points to node 6.
Combined:
3 -> 2 -> 1 -> 6 -> 5 -> 4
Update:
ktail = node 4
head = node 7
FINAL INCOMPLETE GROUP:
--------------------------------------------------------
Only node 7 remains.
count = 1
k = 3
count != k.
Do not reverse node 7.
Final connection:
node4.next = node7
FINAL OUTPUT:
--------------------------------------------------------
3 -> 2 -> 1 -> 6 -> 5 -> 4 -> 7
9. UNDERSTANDING THE MOST IMPORTANT POINTER CHANGES
--------------------------------------------------------
NORMAL LINKED-LIST REVERSAL:
--------------------------------------------------------
Before:
A -> B -> C -> None
After:
C -> B -> A -> None
We change the direction of the next references.
GROUP REVERSAL:
--------------------------------------------------------
Original:
1 -> 2 -> 3 -> 4 -> 5 -> 6
k = 2
First group:
1 -> 2
becomes:
2 -> 1
Second group:
3 -> 4
becomes:
4 -> 3
Third group:
5 -> 6
becomes:
6 -> 5
Final:
2 -> 1 -> 4 -> 3 -> 6 -> 5
WHY IS ktail IMPORTANT?
--------------------------------------------------------
Each reversed group is initially reversed independently.
The main function must connect them.
Example:
Group 1:
2 -> 1
Group 2:
4 -> 3
Group 3:
6 -> 5
The connections are:
node1.next = node4
node3.next = node6
ktail always identifies the node that needs to be connected
to the next reversed group.
WHY IS newHead IMPORTANT?
--------------------------------------------------------
The beginning of the final linked list changes after
the first group is reversed.
Original head:
node 1
Final head:
node 2
We must save node 2.
Later, head moves to node 3, node 5, and eventually None.
newHead does not move.
It preserves the beginning of the answer.
WHY IS ptr IMPORTANT?
--------------------------------------------------------
Before reversing a group, we must remember where the
next group begins.
ptr moves k steps forward.
After checking k nodes:
ptr points to the first node after the group.
We save that position by later executing:
head = ptr
This allows the algorithm to process the next group.
10. WHY DO WE USE ITERATION?
--------------------------------------------------------
There are two common ways to reverse a linked list:
1. Iteration.
2. Recursion.
This solution uses iteration.
Iteration means:
Repeat a set of instructions using a loop.
The helper uses:
while k > 0
Each loop iteration reverses one node.
WHY IS ITERATION USEFUL HERE?
--------------------------------------------------------
We can control exactly how many nodes are reversed.
We can reverse exactly k nodes.
We do not need recursive function calls.
We use only a fixed number of pointer variables.
The helper uses constant extra space.
11. TIME COMPLEXITY
--------------------------------------------------------
The overall time complexity is:
O(N)
Where:
N = Number of nodes in the linked list.
Let's understand why.
A. CHECKING GROUPS
--------------------------------------------------------
The main function uses ptr to inspect nodes.
For every complete group:
It checks k nodes.
For an incomplete final group:
It checks the remaining nodes.
Across the entire algorithm:
Each node is inspected a constant number of times.
Total checking work:
O(N)
B. REVERSING GROUPS
--------------------------------------------------------
The helper reverses k nodes for each complete group.
For one group:
O(k)
If there are several groups:
The total number of nodes reversed is at most N.
Therefore:
Total reversal work:
O(N)
C. CONNECTING GROUPS
--------------------------------------------------------
For each group, we perform a fixed number of pointer updates.
Examples:
ktail.next = revHead
ktail = head
head = ptr
Each operation takes:
O(1)
There are at most N/k complete groups.
The total connection work is:
O(N/k)
Because k is at least 1:
O(N/k) is no greater than O(N).
D. TOTAL TIME
--------------------------------------------------------
Checking nodes:
O(N)
Reversing nodes:
O(N)
Connecting groups:
O(N)
Overall:
O(N) + O(N) + O(N)
TIME COMPLEXITY:
O(N)
IMPORTANT:
We do not restart a search from the beginning of the
linked list for every group.
The head pointer moves forward.
Each node is processed a constant number of times.
12. SPACE COMPLEXITY
--------------------------------------------------------
The auxiliary space complexity is:
O(1)
WHY?
A. MAIN FUNCTION VARIABLES
--------------------------------------------------------
The main function uses:
ptr
ktail
newHead
head
count
revHead
These are a fixed number of variables.
Their number does not increase when N increases.
Therefore:
O(1)
B. HELPER FUNCTION VARIABLES
--------------------------------------------------------
The helper uses:
newHead
ptr
nextNode
k
These are also a fixed number of variables.
Therefore:
O(1)
C. NO EXTRA LINKED LIST
--------------------------------------------------------
We do not create another linked list.
We do not create a new node for every original node.
We rearrange the existing nodes.
D. NO RECURSION
--------------------------------------------------------
The algorithm does not create recursive function calls.
There is no recursion stack that grows with the list size.
TOTAL AUXILIARY SPACE:
O(1)
IMPORTANT:
The input linked list itself uses O(N) memory.
That memory already exists before the algorithm runs.
When discussing auxiliary space, we count the extra memory
used by the algorithm, not the input structure.
SPACE COMPLEXITY:
O(1)
13. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: K EQUALS ONE
Input:
[1, 2, 3, 4]
k = 1
Expected:
[1, 2, 3, 4]
Reason:
Each group contains one node.
Reversing a single node does not change the list.
EDGE CASE 2: K EQUALS THE ENTIRE LIST LENGTH
Input:
[1, 2, 3, 4]
k = 4
Expected:
[4, 3, 2, 1]
Reason:
The entire linked list is one complete group.
EDGE CASE 3: ONLY ONE NODE
Input:
[1]
k = 1
Expected:
[1]
Reason:
There is only one node.
Reversing it does not change the structure.
EDGE CASE 4: ONE COMPLETE GROUP AND ONE REMAINING NODE
Input:
[1, 2, 3]
k = 2
Expected:
[2, 1, 3]
Reason:
Nodes 1 and 2 are reversed.
Node 3 remains unchanged.
EDGE CASE 5: ONE COMPLETE GROUP AND TWO REMAINING NODES
Input:
[1, 2, 3, 4, 5]
k = 3
Expected:
[3, 2, 1, 4, 5]
Reason:
Only the first three nodes form a complete group.
EDGE CASE 6: TWO COMPLETE GROUPS
Input:
[1, 2, 3, 4, 5, 6]
k = 3
Expected:
[3, 2, 1, 6, 5, 4]
Reason:
Both groups contain exactly three nodes.
EDGE CASE 7: ALL GROUPS COMPLETE
Input:
[1, 2, 3, 4, 5, 6, 7, 8]
k = 2
Expected:
[2, 1, 4, 3, 6, 5, 8, 7]
Reason:
Every group contains exactly two nodes.
EDGE CASE 8: NEGATIVE VALUES
Input:
[-1, -2, -3, -4]
k = 2
Expected:
[-2, -1, -4, -3]
Reason:
The algorithm changes node connections.
It does not depend on whether values are positive or negative.
EDGE CASE 9: DUPLICATE VALUES
Input:
[1, 1, 2, 2, 3]
k = 2
Expected:
[1, 1, 2, 2, 3]
Reason:
The output values look the same, but the nodes are still
rearranged in groups.
The algorithm works with node references, not value comparisons.
14. MY OWN TEST CASES
--------------------------------------------------------
TEST 1: ONE NODE
Input:
values = [1]
k = 1
Expected:
[1]
TEST 2: TWO NODES
Input:
values = [1, 2]
k = 2
Expected:
[2, 1]
TEST 3: ONE REMAINING NODE
Input:
values = [1, 2, 3]
k = 2
Expected:
[2, 1, 3]
TEST 4: TWO GROUPS AND ONE REMAINING NODE
Input:
values = [1, 2, 3, 4, 5]
k = 2
Expected:
[2, 1, 4, 3, 5]
TEST 5: ONE GROUP AND TWO REMAINING NODES
Input:
values = [1, 2, 3, 4, 5]
k = 3
Expected:
[3, 2, 1, 4, 5]
TEST 6: TWO COMPLETE GROUPS
Input:
values = [1, 2, 3, 4, 5, 6]
k = 3
Expected:
[3, 2, 1, 6, 5, 4]
TEST 7: ENTIRE LIST IS ONE GROUP
Input:
values = [1, 2, 3, 4]
k = 4
Expected:
[4, 3, 2, 1]
TEST 8: DUPLICATE VALUES
Input:
values = [1, 1, 2, 2, 3]
k = 2
Expected:
[1, 1, 2, 2, 3]
TEST 9: NEGATIVE VALUES
Input:
values = [-1, -2, -3, -4, -5]
k = 2
Expected:
[-2, -1, -4, -3, -5]
TEST 10: MULTIPLE GROUPS AND REMAINING NODE
Input:
values = [1, 2, 3, 4, 5, 6, 7]
k = 3
Expected:
[3, 2, 1, 6, 5, 4, 7]
15. PYTHON TESTING HELPERS
--------------------------------------------------------
The following helper functions are used only for testing.
They are not required by the LeetCode solution.
A. CREATE A LINKED LIST
--------------------------------------------------------
def create_linked_list(values):
Receives a normal Python list of values.
Example:
values = [1, 2, 3]
We need to create:
1 -> 2 -> 3 -> None
dummy = ListNode(0)
Creates a temporary dummy node.
The dummy node makes construction easier.
It is not part of the returned linked list.
tail = dummy
tail always points to the last node created.
for value in values:
Loops through every value.
tail.next = ListNode(value)
Creates a new node and connects it after the current tail.
tail = tail.next
Moves tail to the new last node.
return dummy.next
Returns the first real node.
We return dummy.next, not dummy.
The dummy node is only used to simplify construction.
B. CONVERT LINKED LIST TO A PYTHON LIST
--------------------------------------------------------
def linked_list_to_list(head):
Receives the first node of a linked list.
result = []
Creates an empty Python list to store values.
current = head
Starts at the first node.
while current is not None:
Visits every node until the end.
result.append(current.val)
Adds the current node's value to the Python list.
current = current.next
Moves to the next node.
return result
Returns the collected values.
Example:
Linked list:
1 -> 2 -> 3 -> None
Returned Python list:
[1, 2, 3]
IMPORTANT:
This helper reads the linked list.
It does not change its node connections.
16. TEST RUNNER
--------------------------------------------------------
def run_tests():
This function executes all ten test cases.
solution = Solution()
Creates one Solution object.
tests = [...]
Stores the input and expected output for every test.
Each test contains:
1. Input values.
2. k.
3. Expected output.
for test_number, (values, k, expected) in enumerate(tests, start=1):
Loops through all test cases.
enumerate gives us:
The test number.
The test data.
head = create_linked_list(values)
Builds a fresh linked list.
result_head = solution.reverseKGroup(head, k)
Runs the algorithm.
actual = linked_list_to_list(result_head)
Converts the result into a normal Python list.
assert actual == expected
Checks whether the result matches the expected answer.
If they match:
The test passes.
If they do not match:
Python raises an AssertionError.
print()
Displays the test result.
17. LEARNING CHECKLIST
--------------------------------------------------------
[ ] I understand what a singly linked list is.
[ ] I understand what a node stores.
[ ] I understand what the next reference stores.
[ ] I understand what None means.
[ ] I understand what a pointer/reference variable means in Python.
[ ] I understand the problem requirements.
[ ] I understand why node values must not be changed.
[ ] I understand why only next references are changed.
[ ] I understand why we must check for k nodes first.
[ ] I understand why an incomplete final group stays unchanged.
[ ] I understand the purpose of head.
[ ] I understand the purpose of ptr.
[ ] I understand the purpose of ktail.
[ ] I understand the purpose of newHead.
[ ] I understand the purpose of revHead.
[ ] I understand the purpose of nextNode.
[ ] I understand why count starts at zero for every group.
[ ] I understand the outer while loop.
[ ] I understand the inner while loop.
[ ] I understand why ptr moves forward k times.
[ ] I understand why ptr points to the next group afterward.
[ ] I understand why count == k is required.
[ ] I understand how reverseLinkedList works.
[ ] I understand why nextNode must be saved before changing ptr.next.
[ ] I understand why ptr.next = newHead reverses a link.
[ ] I understand why newHead = ptr moves the reversed head.
[ ] I understand why ptr = nextNode continues the traversal.
[ ] I understand why k decreases after every reversed node.
[ ] I understand why the original group head becomes its tail.
[ ] I understand why ktail = head is correct.
[ ] I understand why ktail.next = revHead connects groups.
[ ] I understand why head = ptr moves to the next group.
[ ] I understand the final ktail.next = head connection.
[ ] I understand the conditional return expression.
[ ] I can dry-run the first group.
[ ] I can dry-run the second group.
[ ] I can dry-run an incomplete final group.
[ ] I understand the O(N) time complexity.
[ ] I understand the O(1) auxiliary space complexity.
[ ] I understand why no new nodes are created by the algorithm.
[ ] I can explain the solution without reading the comments.
[ ] I can implement the solution independently.
18. FINAL ENGINEERING UNDERSTANDING
--------------------------------------------------------
The most important idea in Reverse Nodes in k-Group is:
DO NOT REVERSE A GROUP UNTIL YOU KNOW THAT ALL k NODES EXIST.
The main function manages the groups.
It uses ptr to inspect the next k nodes.
If a complete group exists:
1. Reverse the group.
2. Save the first reversed group's head.
3. Connect the previous group's tail to the current group.
4. Update the current group's tail.
5. Move head to the next group.
If an incomplete group remains:
Do not reverse it.
Connect it to the tail of the last reversed group.
The helper function performs the actual reversal.
It saves the next node before changing the current node's next reference.
This prevents us from losing access to the rest of the group.
The solution rearranges existing nodes.
It does not change their values.
It does not create replacement nodes.
FINAL COMPLEXITIES:
TIME:
O(N)
AUXILIARY SPACE:
O(1)
The central engineering lesson:
A linked-list algorithm is often about controlling references
and preserving access to nodes while changing their connections.
========================================================
19. COMPLETE COPY-READY PYTHON FILE
========================================================
"""
# ========================================================
# 1. LINKED LIST NODE
# ========================================================
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
# ========================================================
# 2. SOLUTION
# ========================================================
class Solution:
    def reverseKGroup(self, head, k):
        ptr = head
        ktail = None
        newHead = None
        while ptr is not None:
            count = 0
            ptr = head
            while count < k and ptr is not None:
                ptr = ptr.next
                count += 1
            if count == k:
                revHead = self.reverseLinkedList(head, k)
                if newHead is None:
                    newHead = revHead
                if ktail is not None:
                    ktail.next = revHead
                ktail = head
                head = ptr
        if ktail is not None:
            ktail.next = head
        return newHead if newHead is not None else head
    def reverseLinkedList(self, head, k):
        newHead = None
        ptr = head
        while k > 0:
            nextNode = ptr.next
            ptr.next = newHead
            newHead = ptr
            ptr = nextNode
            k -= 1
        return newHead
# ========================================================
# 3. TESTING HELPERS
# ========================================================
def create_linked_list(values):
    dummy = ListNode(0)
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next
def linked_list_to_list(head):
    result = []
    current = head
    while current is not None:
        result.append(current.val)
        current = current.next
    return result
# ========================================================
# 4. TEN TEST CASES
# ========================================================
def run_tests():
    solution = Solution()
    tests = [
        ("One node", [1], 1, [1]),
        ("Two nodes", [1, 2], 2, [2, 1]),
        ("One remaining node", [1, 2, 3], 2, [2, 1, 3]),
        ("Two groups and one remaining", [1, 2, 3, 4, 5], 2, [2, 1, 4, 3, 5]),
        ("One group and two remaining", [1, 2, 3, 4, 5], 3, [3, 2, 1, 4, 5]),
        ("Two complete groups", [1, 2, 3, 4, 5, 6], 3, [3, 2, 1, 6, 5, 4]),
        ("Entire list is one group", [1, 2, 3, 4], 4, [4, 3, 2, 1]),
        ("Duplicate values", [1, 1, 2, 2, 3], 2, [1, 1, 2, 2, 3]),
        ("Negative values", [-1, -2, -3, -4, -5], 2, [-2, -1, -4, -3, -5]),
        ("Multiple groups and remainder", [1, 2, 3, 4, 5, 6, 7], 3, [3, 2, 1, 6, 5, 4, 7]),
    ]
    passed = 0
    print("REVERSE NODES IN K-GROUP - TEST RESULTS")
    print("=" * 55)
    for test_number, (name, values, k, expected) in enumerate(tests, start=1):
        head = create_linked_list(values)
        result_head = solution.reverseKGroup(head, k)
        actual = linked_list_to_list(result_head)
        assert actual == expected, (
            f"Test {test_number} FAILED: "
            f"{name}. Expected {expected}, got {actual}"
        )
        print(f"Test {test_number}: PASSED - {name}")
        passed += 1
    print("=" * 55)
    print(f"FINAL RESULT: {passed}/{len(tests)} TESTS PASSED")
# ========================================================
# 5. PROGRAM ENTRY POINT
# ========================================================
if __name__ == "__main__":
    run_tests()