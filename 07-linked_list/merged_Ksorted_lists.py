"""
========================================================
PROBLEM: MERGE K SORTED LISTS
TOPIC: LINKED LIST + MIN HEAP (PRIORITY QUEUE)
APPROACH: MIN HEAP
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
You are given an array of k linked lists.
Each linked list is sorted in ascending order.
Your task is to merge all k linked lists into one single sorted linked list.
The final linked list must also be sorted in ascending order.
IMPORTANT:
We are not simply merging two linked lists. We are merging K linked lists.
Example:
lists = [
    1 -> 4 -> 5,
    1 -> 3 -> 4,
    2 -> 6
]
The three linked lists are already sorted.
We must combine all their nodes into one sorted list.
Output:
1 -> 1 -> 2 -> 3 -> 4 -> 4 -> 5 -> 6
IMPORTANT:
We must preserve ascending order.
We must also handle:
- An empty input.
- Empty linked lists.
- One linked list.
- Multiple linked lists.
- Different linked-list lengths.
The goal is to merge the lists efficiently.
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
EXAMPLE 1: BASIC MERGE
Input:
lists = [
    1 -> 4 -> 5,
    1 -> 3 -> 4,
    2 -> 6
]
Output:
1 -> 1 -> 2 -> 3 -> 4 -> 4 -> 5 -> 6
Explanation:
We have three sorted linked lists.
LIST 1:
1 -> 4 -> 5
LIST 2:
1 -> 3 -> 4
LIST 3:
2 -> 6
We compare the smallest available values.
The smallest value is 1. Add 1 to the result.
The next smallest value is 1. Add 1 to the result.
The next smallest value is 2. Add 2 to the result.
Continue until all nodes are added.
Final linked list:
1 -> 1 -> 2 -> 3 -> 4 -> 4 -> 5 -> 6
EXAMPLE 2: EMPTY INPUT
Input:
lists = []
Output:
None
Explanation:
There are no linked lists to merge.
Therefore, the result is an empty linked list.
EXAMPLE 3: EMPTY LINKED LISTS
Input:
lists = [
    None,
    None
]
Output:
None
Explanation:
The input contains two empty linked lists.
There are no nodes to merge.
EXAMPLE 4: ONE LINKED LIST
Input:
lists = [
    1 -> 2 -> 3
]
Output:
1 -> 2 -> 3
Explanation:
There is only one linked list.
It is already sorted.
Therefore, we return it as the result.
EXAMPLE 5: DIFFERENT LENGTHS
Input:
lists = [
    1 -> 5 -> 9,
    2,
    3 -> 4 -> 8 -> 10
]
Output:
1 -> 2 -> 3 -> 4 -> 5 -> 8 -> 9 -> 10
Explanation:
The linked lists have different lengths.
We continue merging until every node has been processed.
IMPORTANT:
The algorithm must not assume that all linked lists have the same length.
3. MY APPROACH: MIN HEAP
--------------------------------------------------------
I use a MIN HEAP to merge the linked lists efficiently.
WHAT IS A MIN HEAP?
A min heap is a data structure that allows us to access the smallest element quickly.
The smallest element is always available at the root.
In Python, we can use:
heapq
The heapq module provides min-heap operations.
IMPORTANT:
A min heap does not automatically sort every element.
Instead, it keeps the smallest element available at the front of the heap.
THE MAIN IDEA:
--------------------------------------------------------
We have K sorted linked lists.
Because each linked list is already sorted, we only need to compare the first available node from each linked list.
WHY?
The first node is the smallest remaining node in its own linked list.
Therefore, the smallest remaining node across all linked lists must be among these first available nodes.
OUR ALGORITHM:
--------------------------------------------------------
STEP 1:
Create an empty min heap.
STEP 2:
Insert the first node of every non-empty linked list.
STEP 3:
Create a dummy node for the result.
STEP 4:
While the heap is not empty:
- Remove the smallest node from the heap.
- Attach that node to the result linked list.
- If the removed node has a next node, insert the next node into the heap.
STEP 5:
Return the node after the dummy node.
IMPORTANT:
We insert only one node from each linked list initially.
When a node is removed from the heap, we insert its next node.
This means the heap contains at most K nodes.
WHY DO WE USE A MIN HEAP?
--------------------------------------------------------
Imagine that we have these linked lists:
LIST 1:
1 -> 4 -> 5
LIST 2:
1 -> 3 -> 4
LIST 3:
2 -> 6
Initially, the heap contains:
1, 1, 2
We need the smallest available value.
The min heap gives us:
1
After removing the first 1, we insert its next node:
4
The heap now contains:
1, 2, 4
The next smallest value is:
1
After removing that 1, we insert its next node:
3
The heap now contains:
2, 3, 4
We repeat this process.
IMPORTANT:
We never need to search through every node to find the next smallest value.
The min heap manages that comparison for us.
4. UNDERSTANDING THE DATA STRUCTURES
--------------------------------------------------------
A. LINKED LIST
--------------------------------------------------------
A linked list is a collection of nodes.
Each node stores:
1. A value.
2. A reference to the next node.
Example:
1 -> 4 -> 5 -> None
Node 1:
val = 1
next points to node 4.
Node 4:
val = 4
next points to node 5.
Node 5:
val = 5
next = None
In this problem, every input is a linked list.
B. MIN HEAP
--------------------------------------------------------
A min heap keeps the smallest available element at the root.
Example:
Heap:
[1, 2, 4]
The smallest element is:
1
When we remove the smallest element, the heap reorganizes itself.
The next smallest element becomes available.
IMPORTANT:
Python's heapq uses a list to represent the heap.
We use:
heapq.heappush()
heapq.heappop()
heappush():
Inserts an element into the heap.
heappop():
Removes and returns the smallest element.
C. DUMMY NODE
--------------------------------------------------------
We create a dummy node before building the result.
Example:
dummy -> None
We also create a pointer:
current = dummy
Whenever we select a node, we attach it after current.
Then we move current forward.
Example:
dummy -> 1 -> 2 -> 3
The dummy node makes it easier to build the result.
We do not need a special case for the first real node.
IMPORTANT:
The dummy node is not part of the final answer.
We return:
dummy.next
D. POINTER
--------------------------------------------------------
A pointer is a reference to an object.
In this problem:
current:
Points to the last node in the result list.
node:
Represents the smallest node removed from the heap.
node.next:
Points to the next node in that node's original list.
We use these references to connect the result without searching through the linked lists.
E. HEAP ENTRY
--------------------------------------------------------
We insert tuples into the heap:
(value, counter, node)
Example:
(1, 0, node1)
The tuple contains:
value:
The value used to compare heap entries.
counter:
A unique number used to break ties.
node:
The actual linked-list node.
WHY DO WE USE A COUNTER?
--------------------------------------------------------
Python compares tuple elements from left to right.
Suppose two nodes have the same value:
(1, node1)
(1, node2)
Python may try to compare node1 and node2.
Our ListNode objects do not define ordering comparisons.
This can cause a TypeError.
Instead, we use:
(1, 0, node1)
(1, 1, node2)
Python compares:
1 and 1.
They are equal.
Then it compares:
0 and 1.
The counter is different.
Therefore, Python does not need to compare the nodes.
IMPORTANT:
The counter does not affect the sorted values.
It only makes heap entries safely comparable.
5. PYTHON SOLUTION
--------------------------------------------------------
"""

import heapq

# Create a node for each linked-list element.
class ListNode:
    def __init__(self, val=0, next=None):
        # Store the value inside the node.
        self.val = val
        # Reference to the next node.
        self.next = next


class Solution:
    def mergeKLists(self, lists):
        # Create an empty min heap.
        min_heap = []
        # Create a unique counter for heap entries.
        counter = 0
        # Insert the first node of every non-empty list.
        for node in lists:
            # Check whether the linked list is not empty.
            if node is not None:
                # Insert value, counter, and node into the heap.
                heapq.heappush(min_heap, (node.val, counter, node))
                # Increase the counter.
                counter += 1
        # Create a dummy node for the result.
        dummy = ListNode(0)
        # Current points to the last node in the result.
        current = dummy
        # Continue while the heap contains nodes.
        while min_heap:
            # Remove the smallest available node.
            value, _, node = heapq.heappop(min_heap)
            # Attach the smallest node to the result.
            current.next = node
            # Move current to the newly attached node.
            current = current.next
            # Check whether the removed node has a next node.
            if node.next is not None:
                # Insert the next node into the heap.
                heapq.heappush(min_heap, (node.next.val, counter, node.next))
                # Increase the counter.
                counter += 1
        # End the resulting linked list.
        current.next = None
        # Return the first real node.
        return dummy.next


"""
6. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
A. IMPORT HEAPQ
--------------------------------------------------------
import heapq
Imports Python's heapq module.
We need this module to use a min heap.
The two main operations are:
heapq.heappush()
Inserts an element into the heap.
heapq.heappop()
Removes and returns the smallest element.
WHY DO WE NEED HEAPQ?
We must repeatedly find the smallest available node among K linked lists.
A min heap allows us to do this efficiently.
B. CREATE THE LINKED-LIST NODE
--------------------------------------------------------
class ListNode:
Creates a class called ListNode.
Each object represents one linked-list node.
def __init__(self, val=0, next=None):
This is the constructor.
Python automatically calls __init__ when we create a new ListNode object.
val:
The value stored inside the node.
next:
The reference to the next node.
self.val = val
Stores the value inside the node.
Example:
node = ListNode(5)
Then:
node.val = 5
self.next = next
Stores the reference to the next node.
Example:
node1 = ListNode(1)
node2 = ListNode(2)
node1.next = node2
The linked list becomes:
1 -> 2
IMPORTANT:
Each linked-list node stores:
1. val
2. next
C. CREATE THE SOLUTION CLASS
--------------------------------------------------------
class Solution:
Creates the class that contains our algorithm.
def mergeKLists(self, lists):
Defines the method that merges the K linked lists.
lists:
The input array containing the linked-list heads.
Example:
lists = [
    head1,
    head2,
    head3
]
Each head points to the first node of one linked list.
D. CREATE THE MIN HEAP
--------------------------------------------------------
min_heap = []
Creates an empty Python list.
We use this list as our min heap.
IMPORTANT:
The list is not an ordinary sorted list.
The heapq module maintains the heap structure when we insert or remove elements.
Initially:
min_heap = []
E. CREATE THE COUNTER
--------------------------------------------------------
counter = 0
Creates a counter.
We use it to make heap entries unique.
WHY?
Two nodes may have the same value.
Example:
Node 1:
val = 1
Node 2:
val = 1
If we insert only:
(1, node1)
(1, node2)
Python may try to compare the node objects.
That can cause a TypeError.
Instead, we insert:
(1, 0, node1)
(1, 1, node2)
The counter provides a unique comparison value.
IMPORTANT:
The counter is not the linked-list value.
It only prevents Python from comparing ListNode objects.
F. INSERT THE FIRST NODE OF EACH LINKED LIST
--------------------------------------------------------
for node in lists:
Loops through every linked-list head.
Example:
lists = [
    head1,
    head2,
    head3
]
The loop visits:
First:
head1
Second:
head2
Third:
head3
if node is not None:
Checks whether the current linked list is empty.
If node is None:
There is no node to insert.
If node is not None:
The linked list contains at least one node.
heapq.heappush(min_heap, (node.val, counter, node))
Inserts a tuple into the min heap.
The tuple contains:
node.val:
The value used to compare entries.
counter:
The unique tie-breaker.
node:
The actual linked-list node.
Example:
node.val = 1
counter = 0
We insert:
(1, 0, node)
IMPORTANT:
We insert only the first node of each non-empty list.
WHY NOT INSERT EVERY NODE INITIALLY?
Because every linked list is already sorted.
The first node is the smallest remaining node in its own linked list.
We only need one available node from each list to identify the smallest value globally.
counter += 1
Increases the counter.
Example:
Before:
counter = 0
After:
counter = 1
The next heap entry receives a different counter.
G. CREATE THE DUMMY NODE
--------------------------------------------------------
dummy = ListNode(0)
Creates a dummy node.
It is used as the starting point of the result list.
Example:
dummy -> None
The dummy node is not part of the final answer.
current = dummy
Creates a pointer called current.
It initially points to the dummy node.
WHY?
Whenever we select a node from the heap, we attach it after current.
Then we move current forward.
Example:
dummy -> 1 -> 2
After attaching node 2:
current points to node 2.
IMPORTANT:
dummy stays at the beginning.
current moves as the result grows.
H. PROCESS THE MIN HEAP
--------------------------------------------------------
while min_heap:
Continues while the heap is not empty.
If the heap contains elements:
The condition is True.
If the heap is empty:
The condition is False.
WHY DO WE CONTINUE UNTIL THE HEAP IS EMPTY?
Because the heap represents the nodes that are currently available for selection.
When we remove a node, we may insert its next node.
Therefore, we continue until every linked-list node has been processed.
value, _, node = heapq.heappop(min_heap)
Removes the smallest tuple from the heap.
Example:
Heap:
[
    (1, 0, node1),
    (2, 2, node3),
    (4, 1, node2)
]
The smallest tuple is removed.
The returned values are assigned to:
value:
The node's value.
_:
The counter.
node:
The actual linked-list node.
WHY DO WE USE UNDERSCORE?
We do not need the counter after removing the tuple.
The underscore is a common Python convention for a value we intentionally do not use.
IMPORTANT:
heapq.heappop() returns the smallest heap entry.
I. ATTACH THE NODE TO THE RESULT
--------------------------------------------------------
current.next = node
Connects the selected node to the result linked list.
Example:
Before:
dummy -> 1
current points to node 1.
The selected node is node 2.
After:
dummy -> 1 -> 2
current.next now points to node 2.
current = current.next
Moves current forward.
Before:
current points to node 1.
After:
current points to node 2.
WHY DO WE MOVE CURRENT?
Because node 2 is now the last node in the result.
The next selected node must be attached after node 2.
IMPORTANT:
We reuse the original linked-list nodes.
We do not create a new node for every selected value.
J. INSERT THE NEXT NODE
--------------------------------------------------------
if node.next is not None:
Checks whether the selected node has a next node in its original linked list.
Example:
Original list:
1 -> 4 -> 5
If we remove node 1:
node.next points to node 4.
Therefore:
node.next is not None
The condition is True.
If we remove node 5:
node.next is None.
The condition is False.
heapq.heappush(min_heap, (node.next.val, counter, node.next))
Inserts the next node into the heap.
Example:
We just removed:
1
Its next node is:
4
We insert:
(4, counter, node4)
WHY DO WE INSERT THE NEXT NODE?
Because the next node is now the smallest available unprocessed node from that linked list.
We must make it available for comparison with the other linked lists.
counter += 1
Increases the counter again.
This gives the next heap entry a unique counter.
IMPORTANT:
We insert the next node only after removing the current node.
This keeps at most one available node per input list.
K. END THE RESULT LINKED LIST
--------------------------------------------------------
current.next = None
Makes sure the final node points to None.
This clearly marks the end of the resulting linked list.
L. RETURN THE RESULT
--------------------------------------------------------
return dummy.next
Returns the first real node in the result.
WHY NOT RETURN dummy?
Because dummy is only a helper node.
Example:
dummy -> 1 -> 1 -> 2 -> 3
The actual answer begins at:
dummy.next
Therefore, we return:
1 -> 1 -> 2 -> 3
IMPORTANT:
The dummy node is not included in the answer.
8. COMPLETE DRY RUN
--------------------------------------------------------
Input:
lists = [
    1 -> 4 -> 5,
    1 -> 3 -> 4,
    2 -> 6
]
We have:
K = 3 linked lists.
TOTAL NODES:
8
INITIAL STATE:
--------------------------------------------------------
min_heap = []
counter = 0
dummy -> None
current = dummy
OPERATION 1:
--------------------------------------------------------
INSERT THE FIRST NODE OF EACH LINKED LIST.
LIST 1:
1 -> 4 -> 5
Insert node 1.
Heap:
[(1, 0, node1)]
counter = 1
LIST 2:
1 -> 3 -> 4
Insert node 1.
Heap:
[(1, 0, node1), (1, 1, node2)]
counter = 2
LIST 3:
2 -> 6
Insert node 2.
Heap:
[
    (1, 0, node1),
    (1, 1, node2),
    (2, 2, node3)
]
counter = 3
IMPORTANT:
The heap contains the first node of every list.
OPERATION 2:
--------------------------------------------------------
REMOVE THE SMALLEST NODE.
heapq.heappop(min_heap)
The smallest value is:
1
We remove node1.
Remaining heap:
[
    (1, 1, node2),
    (2, 2, node3)
]
Attach node1 to the result.
Result:
1
current points to node1.
Now check:
node1.next
It points to:
4
Insert node 4 into the heap.
Heap:
[
    (1, 1, node2),
    (2, 2, node3),
    (4, 3, node4)
]
counter = 4
OPERATION 3:
--------------------------------------------------------
REMOVE THE SMALLEST NODE.
The smallest value is:
1
We remove node2.
Remaining heap:
[
    (2, 2, node3),
    (4, 3, node4)
]
Attach node2.
Result:
1 -> 1
current points to node2.
Check:
node2.next
It points to:
3
Insert node 3.
Heap:
[
    (2, 2, node3),
    (4, 3, node4),
    (3, 4, node5)
]
The heap internally maintains its min-heap structure.
OPERATION 4:
--------------------------------------------------------
REMOVE THE SMALLEST NODE.
The smallest value is:
2
We remove node3.
Remaining heap:
[
    (3, 4, node5),
    (4, 3, node4)
]
Attach node3.
Result:
1 -> 1 -> 2
current points to node3.
Check:
node3.next
It points to:
6
Insert node 6.
Heap:
[
    (3, 4, node5),
    (4, 3, node4),
    (6, 5, node6)
]
OPERATION 5:
--------------------------------------------------------
REMOVE THE SMALLEST NODE.
The smallest value is:
3
We remove node5.
Remaining heap:
[
    (4, 3, node4),
    (6, 5, node6)
]
Attach node5.
Result:
1 -> 1 -> 2 -> 3
current points to node5.
Check:
node5.next
It points to:
4
Insert node 4.
Heap:
[
    (4, 3, node4),
    (6, 5, node6),
    (4, 6, node7)
]
OPERATION 6:
--------------------------------------------------------
REMOVE THE SMALLEST NODE.
The smallest value is:
4
We remove node4.
Remaining heap:
[
    (4, 6, node7),
    (6, 5, node6)
]
Attach node4.
Result:
1 -> 1 -> 2 -> 3 -> 4
current points to node4.
Check:
node4.next
It points to:
5
Insert node 5.
Heap:
[
    (4, 6, node7),
    (6, 5, node6),
    (5, 7, node8)
]
OPERATION 7:
--------------------------------------------------------
REMOVE THE SMALLEST NODE.
The smallest value is:
4
We remove node7.
Remaining heap:
[
    (5, 7, node8),
    (6, 5, node6)
]
Attach node7.
Result:
1 -> 1 -> 2 -> 3 -> 4 -> 4
current points to node7.
Check:
node7.next
It is None.
There is no next node to insert.
OPERATION 8:
--------------------------------------------------------
REMOVE THE SMALLEST NODE.
The smallest value is:
5
We remove node8.
Remaining heap:
[
    (6, 5, node6)
]
Attach node8.
Result:
1 -> 1 -> 2 -> 3 -> 4 -> 4 -> 5
current points to node8.
Check:
node8.next
It is None.
There is no next node to insert.
OPERATION 9:
--------------------------------------------------------
REMOVE THE SMALLEST NODE.
The smallest value is:
6
We remove node6.
Heap becomes:
[]
Attach node6.
Result:
1 -> 1 -> 2 -> 3 -> 4 -> 4 -> 5 -> 6
current points to node6.
Check:
node6.next
It is None.
There is no next node to insert.
FINAL OPERATION:
--------------------------------------------------------
The heap is empty.
while min_heap:
The condition is now False.
The loop ends.
Set:
current.next = None
Return:
dummy.next
FINAL OUTPUT:
1 -> 1 -> 2 -> 3 -> 4 -> 4 -> 5 -> 6
DRY RUN SUMMARY:
--------------------------------------------------------
Step   Selected Value   Heap After Processing
1      1                1, 2, 4
2      1                2, 3, 4
3      2                3, 4, 6
4      3                4, 4, 6
5      4                4, 5, 6
6      4                5, 6
7      5                6
8      6                Empty
FINAL RESULT:
1 -> 1 -> 2 -> 3 -> 4 -> 4 -> 5 -> 6
IMPORTANT:
The exact internal order of equal-priority heap entries is controlled by the counter.
The final linked-list values remain sorted.
9. WHY DO WE USE A MIN HEAP?
--------------------------------------------------------
We need to repeatedly select the smallest available node from K sorted linked lists.
Without a min heap:
We could compare the first available node from every list.
If K = 100:
We may need to compare up to 100 nodes to find the smallest one.
We repeat this process for every output node.
This can take:
O(N * K)
time in the straightforward scanning approach.
WITH A MIN HEAP:
--------------------------------------------------------
We insert at most K nodes into the heap.
The heap gives us the smallest node.
Removing the smallest node takes:
O(log K)
Inserting the next node also takes:
O(log K)
We process N total nodes.
Therefore, the overall time is:
O(N log K)
IMPORTANT:
The heap makes selecting the next smallest node efficient.
10. WHY DO WE INSERT ONLY ONE NODE FROM EACH LIST?
--------------------------------------------------------
This is one of the most important ideas in the problem.
Suppose we have:
LIST 1:
1 -> 4 -> 5
LIST 2:
2 -> 3 -> 6
The first node in each list is:
1 and 2
Because the lists are sorted:
Every remaining node in LIST 1 is greater than or equal to 1.
Every remaining node in LIST 2 is greater than or equal to 2.
Therefore, the smallest remaining value across both lists must be either 1 or 2.
We do not need to insert every node initially.
After removing 1, we make 4 available.
Now the available nodes are:
2 and 4
The smallest remaining value must be one of these.
This process continues.
IMPORTANT:
The sorted property of each linked list makes this strategy work.
11. TIME COMPLEXITY
--------------------------------------------------------
Let:
K = Number of linked lists.
N = Total number of nodes across all linked lists.
Example:
LIST 1:
1 -> 4 -> 5
LIST 2:
1 -> 3 -> 4
LIST 3:
2 -> 6
K = 3
N = 8
A. INITIAL HEAP INSERTION
--------------------------------------------------------
We loop through all K linked lists.
For every non-empty linked list, we insert its first node into the heap.
Each heap insertion takes:
O(log K)
There are at most K initial insertions.
Therefore:
O(K log K)
B. PROCESSING ALL NODES
--------------------------------------------------------
Every node is removed from the heap exactly once.
heapq.heappop():
O(log K)
Every node except the last node of its original list may cause another node to be inserted.
heapq.heappush():
O(log K)
We process N nodes.
Therefore, the heap operations take:
O(N log K)
C. TOTAL TIME COMPLEXITY
--------------------------------------------------------
Initial insertion:
O(K log K)
Processing:
O(N log K)
Total:
O(K log K + N log K)
Because every non-empty linked list contains at least one node, K is at most N when K is positive.
Therefore, the overall time complexity is:
O(N log K)
IMPORTANT:
This is the standard time complexity for the min-heap solution.
12. SPACE COMPLEXITY
--------------------------------------------------------
O(K)
Let's understand why.
A. MIN HEAP SPACE
--------------------------------------------------------
Initially, we insert at most one node from each linked list.
Therefore, the heap contains at most K entries.
When we remove a node from one list, we may insert the next node from that same list.
We still maintain at most one available node per list.
Therefore:
Heap space = O(K)
B. COUNTER SPACE
--------------------------------------------------------
We use one integer counter.
It does not grow into a separate collection.
Therefore:
Counter space = O(1)
C. DUMMY NODE
--------------------------------------------------------
We create one dummy node.
Therefore:
Dummy-node space = O(1)
D. RESULT LINKED LIST
--------------------------------------------------------
We reuse the original linked-list nodes.
We do not create a separate copy of all N nodes.
Therefore, the result construction does not require an additional O(N) collection of nodes.
TOTAL AUXILIARY SPACE:
--------------------------------------------------------
Heap = O(K)
Counter = O(1)
Dummy node = O(1)
Overall auxiliary space:
O(K)
IMPORTANT:
This solution reuses the input nodes.
If we created a new node for every output value, the additional space analysis would be different.
13. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: EMPTY INPUT
Input:
lists = []
Expected:
None
Reason:
There are no linked lists.
The heap remains empty.
We return dummy.next, which is None.
EDGE CASE 2: ALL LINKED LISTS ARE EMPTY
Input:
lists = [
    None,
    None,
    None
]
Expected:
None
Reason:
No node is inserted into the heap.
The result remains empty.
EDGE CASE 3: ONE LINKED LIST
Input:
lists = [
    1 -> 2 -> 3
]
Expected:
1 -> 2 -> 3
Reason:
The algorithm processes the nodes in their existing sorted order.
EDGE CASE 4: ONE EMPTY AND ONE NON-EMPTY LIST
Input:
lists = [
    None,
    1 -> 3 -> 5
]
Expected:
1 -> 3 -> 5
Reason:
We skip the empty linked list.
We process the non-empty linked list normally.
EDGE CASE 5: DUPLICATE VALUES
Input:
lists = [
    1 -> 3,
    1 -> 2
]
Expected:
1 -> 1 -> 2 -> 3
Reason:
The heap supports duplicate values.
The counter prevents Python from comparing the ListNode objects when values are equal.
EDGE CASE 6: DIFFERENT LINKED-LIST LENGTHS
Input:
lists = [
    1,
    2 -> 4,
    3 -> 5 -> 6 -> 7
]
Expected:
1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7
Reason:
We insert the next node only when it exists.
A linked list can finish before the others.
EDGE CASE 7: NEGATIVE VALUES
Input:
lists = [
    -5 -> -1,
    -3 -> 0
]
Expected:
-5 -> -3 -> -1 -> 0
Reason:
The min heap compares negative values correctly.
EDGE CASE 8: ONE NODE IN EACH LIST
Input:
lists = [
    3,
    1,
    2
]
Expected:
1 -> 2 -> 3
Reason:
The heap selects the smallest available node from all three lists.
EDGE CASE 9: ALREADY SORTED INPUT LISTS
Input:
lists = [
    1 -> 2 -> 3,
    4 -> 5 -> 6
]
Expected:
1 -> 2 -> 3 -> 4 -> 5 -> 6
Reason:
The algorithm still processes every node.
It does not assume that the lists overlap.
EDGE CASE 10: MANY LINKED LISTS
Input:
lists = [
    1,
    2,
    3,
    4,
    5
]
Expected:
1 -> 2 -> 3 -> 4 -> 5
Reason:
The heap can manage many available nodes.
Its operations depend on the number of lists, not on searching through all N nodes.
14. MY OWN TEST CASES
--------------------------------------------------------
TEST 1: BASIC MERGE
Input:
[
    1 -> 4 -> 5,
    1 -> 3 -> 4,
    2 -> 6
]
Expected:
1 -> 1 -> 2 -> 3 -> 4 -> 4 -> 5 -> 6
TEST 2: EMPTY INPUT
Input:
[]
Expected:
None
TEST 3: ALL EMPTY LISTS
Input:
[
    None,
    None
]
Expected:
None
TEST 4: ONE LINKED LIST
Input:
[
    1 -> 2 -> 3
]
Expected:
1 -> 2 -> 3
TEST 5: DUPLICATE VALUES
Input:
[
    1 -> 3,
    1 -> 2
]
Expected:
1 -> 1 -> 2 -> 3
TEST 6: NEGATIVE VALUES
Input:
[
    -5 -> -1,
    -3 -> 0
]
Expected:
-5 -> -3 -> -1 -> 0
TEST 7: DIFFERENT LENGTHS
Input:
[
    1,
    2 -> 4,
    3 -> 5 -> 6 -> 7
]
Expected:
1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7
TEST 8: ONE NODE IN EACH LIST
Input:
[
    3,
    1,
    2
]
Expected:
1 -> 2 -> 3
TEST 9: EMPTY AND NON-EMPTY LISTS
Input:
[
    None,
    1 -> 3 -> 5,
    None,
    2 -> 4
]
Expected:
1 -> 2 -> 3 -> 4 -> 5
TEST 10: MANY LINKED LISTS
Input:
[
    1 -> 5 -> 9,
    2 -> 6,
    3 -> 7,
    4 -> 8
]
Expected:
1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8 -> 9
15. MY LEARNING CHECKLIST
--------------------------------------------------------
[ ] I understand what a linked list is.
[ ] I understand what a linked-list node stores.
[ ] I understand what a linked-list head represents.
[ ] I understand what a linked-list next reference does.
[ ] I understand what Merge K Sorted Lists means.
[ ] I understand why every input list is already sorted.
[ ] I understand what K represents.
[ ] I understand what N represents.
[ ] I understand what a min heap is.
[ ] I understand why the smallest value is available at the root.
[ ] I understand how Python's heapq module works.
[ ] I understand heapq.heappush().
[ ] I understand heapq.heappop().
[ ] I understand why we insert the first node of each list.
[ ] I understand why we do not insert every node initially.
[ ] I understand why the next node becomes available after removal.
[ ] I understand why we use a counter.
[ ] I understand why Python must not compare ListNode objects.
[ ] I understand what a tuple stores in the heap.
[ ] I understand what the dummy node does.
[ ] I understand why current initially points to dummy.
[ ] I understand how current.next attaches a node.
[ ] I understand why current moves forward.
[ ] I understand how node.next identifies the next available node.
[ ] I understand why we return dummy.next.
[ ] I understand why the original nodes are reused.
[ ] I can dry-run the heap after each operation.
[ ] I can dry-run the resulting linked list.
[ ] I understand why each node is removed exactly once.
[ ] I understand why heap operations take O(log K).
[ ] I understand why the total time is O(N log K).
[ ] I understand why the heap uses O(K) auxiliary space.
[ ] I understand the empty-input edge case.
[ ] I understand the duplicate-value edge case.
[ ] I understand the different-length edge case.
[ ] I can implement the solution without looking at the code.
========================================================
FINAL ENGINEERING UNDERSTANDING
========================================================
The most important idea in this problem is that each linked list is already sorted.
We do not need to search through every node to find the next smallest value.
Instead, we keep one available node from each non-empty linked list inside a min heap.
MIN HEAP:
Finds the smallest available node efficiently.
LINKED LIST:
Stores the nodes and their next references.
DUMMY NODE:
Provides a starting point for building the result.
CURRENT POINTER:
Tracks the last node in the result.
When we process a node:
1. Remove the smallest node from the heap.
2. Attach it to the result.
3. Move current forward.
4. Insert the next node from the same linked list, if one exists.
We repeat this until the heap is empty.
This gives us:
TIME:
O(N log K)
AUXILIARY SPACE:
O(K)
WHERE:
N = Total number of nodes.
K = Number of linked lists.
The central engineering idea:
Because every input list is sorted, we only need to compare the first unprocessed node from each list.
The min heap makes that comparison efficient.
========================================================
"""
# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------

def build_linked_list(values):
    """Create a linked list from a Python list of values."""
    dummy = ListNode(0)
    current = dummy
    for value in values:
        current.next = ListNode(value)
        current = current.next
    return dummy.next


def linked_list_to_list(head):
    """Convert a linked list into a Python list for testing."""
    result = []
    while head is not None:
        result.append(head.val)
        head = head.next
    return result


def build_input_lists(list_values):
    """Create multiple linked lists from lists of values."""
    return [
        build_linked_list(values)
        for values in list_values
    ]


def run_tests():
    test_cases = [
        {
            "name": "Basic merge",
            "input": [
                [1, 4, 5],
                [1, 3, 4],
                [2, 6]
            ],
            "expected": [1, 1, 2, 3, 4, 4, 5, 6]
        },
        {
            "name": "Empty input",
            "input": [],
            "expected": []
        },
        {
            "name": "All empty lists",
            "input": [
                [],
                []
            ],
            "expected": []
        },
        {
            "name": "One linked list",
            "input": [
                [1, 2, 3]
            ],
            "expected": [1, 2, 3]
        },
        {
            "name": "Duplicate values",
            "input": [
                [1, 3],
                [1, 2]
            ],
            "expected": [1, 1, 2, 3]
        },
        {
            "name": "Negative values",
            "input": [
                [-5, -1],
                [-3, 0]
            ],
            "expected": [-5, -3, -1, 0]
        },
        {
            "name": "Different lengths",
            "input": [
                [1],
                [2, 4],
                [3, 5, 6, 7]
            ],
            "expected": [1, 2, 3, 4, 5, 6, 7]
        },
        {
            "name": "One node in each list",
            "input": [
                [3],
                [1],
                [2]
            ],
            "expected": [1, 2, 3]
        },
        {
            "name": "Empty and non-empty lists",
            "input": [
                [],
                [1, 3, 5],
                [],
                [2, 4]
            ],
            "expected": [1, 2, 3, 4, 5]
        },
        {
            "name": "Many linked lists",
            "input": [
                [1, 5, 9],
                [2, 6],
                [3, 7],
                [4, 8]
            ],
            "expected": [1, 2, 3, 4, 5, 6, 7, 8, 9]
        }
    ]
    passed = 0
    print("MERGE K SORTED LISTS - TEST RESULTS")
    print("----------------------------------------------")
    for test in test_cases:
        # Build the input linked lists.
        lists = build_input_lists(test["input"])
        # Create a new solution object.
        solution = Solution()
        # Run the algorithm.
        merged_head = solution.mergeKLists(lists)
        # Convert the output linked list into a Python list.
        actual = linked_list_to_list(merged_head)
        # Get the expected output.
        expected = test["expected"]
        print("Test:", test["name"])
        print("Expected:", expected)
        print("Actual:  ", actual)
        if actual == expected:
            print("Status: PASS")
            passed += 1
        else:
            print("Status: FAIL")
        print("----------------------------------------------")
    print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")


if __name__ == "__main__":
    run_tests()