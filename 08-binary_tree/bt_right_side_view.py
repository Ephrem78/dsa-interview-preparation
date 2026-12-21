
"""
========================================================
PROBLEM: BINARY TREE RIGHT SIDE VIEW
TOPIC: BINARY TREE + QUEUE
APPROACH: BREADTH-FIRST SEARCH (BFS) + LEVEL-ORDER TRAVERSAL
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given the root of a binary tree:
Imagine yourself standing on the right side of the tree.
Return the values of the nodes that you can see.
The values must be ordered from top to bottom.
In simple words:
Imagine looking at a binary tree from its right side.
At every level, identify the node that is visible from the right.
Return those node values in a list.
IMPORTANT:
We only need ONE node from each level.
That node is the RIGHTMOST visible node.
Example:
        1
       / \
      2   3
       \   \
        5   4
From the right side, we can see:
Level 0: 1
Level 1: 3
Level 2: 4
Result:
[1, 3, 4]
IMPORTANT:
The rightmost visible node is not necessarily a node
that has a right child or belongs to the right subtree.
It is the last node visited at each level when using
BFS with left-to-right child insertion.
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
root = [1, 2, 3, None, 5, None, 4]
Output:
[1, 3, 4]
Explanation:
The tree looks like:
        1
       / \
      2   3
       \   \
        5   4
From the right side:
Level 0: Node 1
Level 1: Node 3
Level 2: Node 4
Therefore:
Output = [1, 3, 4]
Example 2:
Input:
root = [1, 2, 3, 4, None, None, None, 5]
Output:
[1, 3, 4, 5]
Explanation:
The tree looks like:
          1
         / \
        2   3
       /   /
      4   None
     /
    5
From the right side:
Level 0: Node 1
Level 1: Node 3
Level 2: Node 4
Level 3: Node 5
Therefore:
Output = [1, 3, 4, 5]
IMPORTANT:
Even though nodes 4 and 5 belong to the left side,
they are visible because there are no nodes to their right
at their respective levels.
Example 3:
Input:
root = [1, None, 3]
Output:
[1, 3]
Explanation:
The tree looks like:
    1
     \
      3
Level 0: Node 1
Level 1: Node 3
Therefore:
Output = [1, 3]
Example 4:
Input:
root = []
Output:
[]
Explanation:
The tree is empty.
There are no nodes to see.
Therefore:
Output = []
3. MY APPROACH: BFS + LEVEL-ORDER TRAVERSAL
--------------------------------------------------------
I use two main data structures:
1. QUEUE
2. RESULT LIST
1. QUEUE
The queue stores tree nodes waiting to be processed.
A queue follows FIFO:
FIRST IN, FIRST OUT.
Python provides deque from the collections module.
We use:
append() = Add a node to the back of the queue.
popleft() = Remove a node from the front of the queue.
2. RESULT LIST
The result list stores the rightmost node value
from every level.
Example:
result = [1, 3, 4]
This means:
Level 0 -> 1
Level 1 -> 3
Level 2 -> 4
MY STEPS:
1. Create an empty result list.
2. Check whether the root is None.
3. If the root is None, return an empty list.
4. Create an empty queue using deque().
5. Add the root node to the queue.
6. Continue while the queue is not empty.
7. Find the number of nodes currently in the queue.
8. Store this number in levelSize.
9. Process exactly levelSize nodes.
10. For every node:
    a. Remove the first node from the queue.
    b. Check whether it is the last node of the current level.
    c. If it is the last node, add its value to result.
    d. Add its left child if it exists.
    e. Add its right child if it exists.
11. Continue until every level has been processed.
12. Return result.
WHY DO WE USE BFS?
BFS means:
BREADTH-FIRST SEARCH.
BFS visits a tree level by level.
Example:
        1
       / \
      2   3
     / \   \
    4   5   6
BFS visits:
Level 0: 1
Level 1: 2, 3
Level 2: 4, 5, 6
Because BFS processes one complete level at a time,
we can easily identify the last node of every level.
WHY DO WE USE levelSize?
levelSize tells us how many nodes belong to
the current level.
We process exactly that number of nodes.
This is important because processing the current level
also adds children belonging to the NEXT level.
We do not want those new children to be processed
as part of the current level.
WHY DO WE ADD LEFT CHILD BEFORE RIGHT CHILD?
We add:
1. Left child.
2. Right child.
This makes the queue process nodes from left to right.
Therefore, the last node processed at each level
is the rightmost node.
4. PYTHON SOLUTION
--------------------------------------------------------
"""
from collections import deque
from typing import Optional, List

class Solution:
    def rightSideView(self, root: Optional['TreeNode']) -> List[int]:
        # Create a list to store the rightmost node of each level
        result = []
        # Return an empty list if the tree is empty
        if root is None:
            return result
        # Create a queue to store tree nodes
        queue = deque()
        # Add the root node to the queue
        queue.append(root)
        # Continue while there are nodes waiting in the queue
        while queue:
            # Find the number of nodes in the current level
            levelSize = len(queue)
            # Process every node belonging to the current level
            for i in range(levelSize):
                # Remove the first node from the queue
                currentNode = queue.popleft()
                # Check whether this is the last node of the current level
                if i == levelSize - 1:
                    # Add the rightmost node's value to the result
                    result.append(currentNode.val)
                # Add the left child to the queue if it exists
                if currentNode.left is not None:
                    queue.append(currentNode.left)
                # Add the right child to the queue if it exists
                if currentNode.right is not None:
                    queue.append(currentNode.right)
        # Return the right side view of the binary tree
        return result

"""
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
from collections import deque
Imports deque from Python's collections module.
What is deque?
Deque means:
DOUBLE-ENDED QUEUE.
It allows us to add and remove elements efficiently
from both ends.
We use it as a normal queue.
Important operations:
append() = Add an element to the back.
popleft() = Remove an element from the front.
Why not use a normal Python list?
We could use:
queue = []
queue.append(root)
currentNode = queue.pop(0)
But pop(0) moves the remaining elements to the left.
This can be inefficient.
deque provides an efficient popleft() operation.
from typing import Optional, List
Imports two Python type hints.
Optional:
Means a variable can contain a value or None.
List:
Means a Python list.
A. CREATE THE SOLUTION CLASS
--------------------------------------------------------
class Solution:
Creates a class called Solution.
LeetCode commonly uses this class structure.
B. CREATE THE FUNCTION
--------------------------------------------------------
def rightSideView(self, root: Optional['TreeNode']) -> List[int]:
Creates a function called rightSideView.
self:
Refers to the current object of the class.
root:
Represents the root node of the binary tree.
Optional['TreeNode']:
Means root can contain:
1. A TreeNode object.
2. None.
Why None?
Because a tree can be empty.
List[int]:
Means the function returns a list of integers.
Example:
[1, 3, 4]
C. CREATE THE RESULT LIST
--------------------------------------------------------
result = []
Creates an empty Python list.
We use this list to store the rightmost node
from every level.
Example:
result = []
After processing the first level:
result = [1]
After processing the second level:
result = [1, 3]
After processing the third level:
result = [1, 3, 4]
IMPORTANT:
We only add ONE value from each level.
D. CHECK WHETHER THE TREE IS EMPTY
--------------------------------------------------------
if root is None:
    return result
Checks whether the root node does not exist.
What does None mean?
None means that there is no object or value.
Example:
root = None
This means the tree is empty.
If the tree is empty:
There are no levels.
There are no visible nodes.
Therefore:
return []
Why do we check this first?
Because we cannot add an empty root node to the queue.
E. CREATE THE QUEUE
--------------------------------------------------------
queue = deque()
Creates an empty queue.
Example:
queue = deque([])
We use the queue to process tree nodes level by level.
Remember:
A queue follows FIFO:
FIRST IN, FIRST OUT.
The first node added is the first node removed.
F. ADD THE ROOT NODE TO THE QUEUE
--------------------------------------------------------
queue.append(root)
Adds the root node to the back of the queue.
Example:
        1
       / \
      2   3
Initially:
queue = deque([])
After:
queue.append(root)
queue = deque([1])
IMPORTANT:
We add the actual TreeNode object.
We do not add only its value.
Why?
Because we need to access its children:
currentNode.left
currentNode.right
G. CONTINUE WHILE THE QUEUE IS NOT EMPTY
--------------------------------------------------------
while queue:
Checks whether the queue contains any nodes.
In Python:
An empty deque is False.
A non-empty deque is True.
Example 1:
queue = deque([])
while queue:
    This loop does not execute.
Example 2:
queue = deque([root])
while queue:
    This loop executes.
Why do we use while?
Because we do not know beforehand how many levels
the binary tree contains.
We continue until all nodes have been processed.
H. FIND THE NUMBER OF NODES IN THE CURRENT LEVEL
--------------------------------------------------------
levelSize = len(queue)
THIS IS ONE OF THE MOST IMPORTANT LINES.
len() counts the number of elements in the queue.
We use it to identify how many nodes belong
to the current level.
Example:
        1
       / \
      2   3
Suppose:
queue = deque([2, 3])
Then:
levelSize = len(queue)
levelSize = 2
This means:
The current level contains two nodes.
IMPORTANT:
We save the size BEFORE processing the level.
Why?
Because processing nodes adds their children
to the queue.
Those children belong to the NEXT level.
We must not include them in the current level.
I. PROCESS EVERY NODE IN THE CURRENT LEVEL
--------------------------------------------------------
for i in range(levelSize):
This loop processes exactly levelSize nodes.
Example:
levelSize = 3
range(3) produces:
0, 1, 2
Therefore:
The loop executes three times.
What does i represent?
i represents the position of the current node
inside the current level.
Example:
Current level:
[2, 3, 4]
First node:
i = 0
Second node:
i = 1
Third node:
i = 2
IMPORTANT:
i starts from zero.
Therefore, the last node has index:
levelSize - 1
J. REMOVE THE FIRST NODE FROM THE QUEUE
--------------------------------------------------------
currentNode = queue.popleft()
Removes and returns the first node in the queue.
Example:
queue = deque([2, 3, 4])
After:
currentNode = queue.popleft()
currentNode = 2
queue = deque([3, 4])
IMPORTANT:
popleft() removes the node from the FRONT.
New nodes will be added to the BACK.
This maintains FIFO order.
Why do we store it in currentNode?
Because we need to:
1. Read its value.
2. Check whether it is the last node of the level.
3. Access its left child.
4. Access its right child.
K. IDENTIFY THE LAST NODE OF THE CURRENT LEVEL
--------------------------------------------------------
if i == levelSize - 1:
THIS IS THE MOST IMPORTANT LINE FOR THE PROBLEM.
It checks whether the current node is the final
node being processed at this level.
Remember:
i starts at zero.
Example:
levelSize = 3
The loop positions are:
i = 0
i = 1
i = 2
The last position is:
levelSize - 1
3 - 1 = 2
Therefore:
if i == 2:
This condition is True only for the third node.
Example:
Current level:
[2, 3, 4]
Iteration 1:
i = 0
0 == 2
FALSE
Iteration 2:
i = 1
1 == 2
FALSE
Iteration 3:
i = 2
2 == 2
TRUE
Therefore:
Node 4 is the last node of this level.
WHY IS THE LAST NODE THE RIGHTMOST NODE?
Because we insert children in this order:
1. Left child.
2. Right child.
BFS processes nodes from left to right.
Therefore, the final node processed at each level
is the rightmost node at that level.
L. ADD THE RIGHTMOST NODE TO THE RESULT
--------------------------------------------------------
result.append(currentNode.val)
Adds the current node's value to the result list.
append() adds an element to the end of a list.
Example:
result = [1]
currentNode.val = 3
After:
result.append(currentNode.val)
result = [1, 3]
IMPORTANT:
We append the node's value.
We do not append the entire TreeNode object.
We only need the integer values.
M. ADD THE LEFT CHILD
--------------------------------------------------------
if currentNode.left is not None:
    queue.append(currentNode.left)
Checks whether the current node has a left child.
Example:
        1
       /
      2
For node 1:
currentNode.left = node 2
Therefore:
currentNode.left is not None
TRUE.
We add node 2 to the queue.
If the left child does not exist:
currentNode.left = None
The condition is FALSE.
Nothing is added.
WHY DO WE ADD THE LEFT CHILD?
Because it belongs to the next level.
We must process all existing nodes
to identify the rightmost node of that level.
N. ADD THE RIGHT CHILD
--------------------------------------------------------
if currentNode.right is not None:
    queue.append(currentNode.right)
Checks whether the current node has a right child.
Example:
        1
         \
          3
For node 1:
currentNode.right = node 3
Therefore:
currentNode.right is not None
TRUE.
We add node 3 to the queue.
WHY DO WE ADD THE RIGHT CHILD AFTER THE LEFT CHILD?
Because we want to process nodes from left to right.
Example:
        1
       / \
      2   3
After processing node 1:
queue = deque([2, 3])
The queue processes:
First: 2
Second: 3
Therefore:
3 is the last node of the level.
It is the rightmost node.
IMPORTANT:
We add children only if they exist.
This prevents None values from entering the queue.
O. RETURN THE RESULT
--------------------------------------------------------
return result
Returns the list containing the rightmost node
from every level.
Example:
result = [1, 3, 4]
The algorithm has processed every level.
Therefore:
[1, 3, 4] is the final answer.
6. COMPLETE DRY RUN
--------------------------------------------------------
Input:
root = [1, 2, 3, None, 5, None, 4]
Tree:
        1
       / \
      2   3
       \   \
        5   4
INITIAL STATE:
result = []
queue = deque([1])
LEVEL 0:
Current queue:
deque([1])
Find the level size:
levelSize = len(queue)
levelSize = 1
We have one node in this level.
ITERATION 1:
i = 0
Remove the first node:
currentNode = queue.popleft()
currentNode.val = 1
queue = deque([])
CHECK WHETHER THIS IS THE LAST NODE:
i == levelSize - 1
0 == 1 - 1
0 == 0
TRUE.
Node 1 is the rightmost node of this level.
Add its value:
result.append(1)
result = [1]
CHECK THE LEFT CHILD:
currentNode.left = node 2
It exists.
Add node 2:
queue = deque([2])
CHECK THE RIGHT CHILD:
currentNode.right = node 3
It exists.
Add node 3:
queue = deque([2, 3])
LEVEL 0 FINISHED.
Current result:
[1]
Next level queue:
[2, 3]
LEVEL 1:
Current queue:
deque([2, 3])
Find the level size:
levelSize = len(queue)
levelSize = 2
This level contains two nodes.
ITERATION 1:
i = 0
Remove the first node:
currentNode = queue.popleft()
currentNode.val = 2
queue = deque([3])
CHECK WHETHER THIS IS THE LAST NODE:
i == levelSize - 1
0 == 2 - 1
0 == 1
FALSE.
Node 2 is NOT the last node of this level.
Do not add its value to result.
CHECK THE LEFT CHILD:
currentNode.left = None
No left child exists.
Do nothing.
CHECK THE RIGHT CHILD:
currentNode.right = node 5
It exists.
Add node 5:
queue = deque([3, 5])
ITERATION 2:
i = 1
Remove the first node:
currentNode = queue.popleft()
currentNode.val = 3
queue = deque([5])
CHECK WHETHER THIS IS THE LAST NODE:
i == levelSize - 1
1 == 2 - 1
1 == 1
TRUE.
Node 3 is the rightmost node of this level.
Add its value:
result.append(3)
result = [1, 3]
CHECK THE LEFT CHILD:
currentNode.left = None
No left child exists.
Do nothing.
CHECK THE RIGHT CHILD:
currentNode.right = node 4
It exists.
Add node 4:
queue = deque([5, 4])
LEVEL 1 FINISHED.
Current result:
[1, 3]
Next level queue:
[5, 4]
IMPORTANT:
Notice that node 5 was added before node 4.
This is because we process node 2 before node 3.
BFS preserves left-to-right order.
LEVEL 2:
Current queue:
deque([5, 4])
Find the level size:
levelSize = len(queue)
levelSize = 2
This level contains two nodes.
ITERATION 1:
i = 0
Remove the first node:
currentNode = queue.popleft()
currentNode.val = 5
queue = deque([4])
CHECK WHETHER THIS IS THE LAST NODE:
0 == 2 - 1
0 == 1
FALSE.
Do not add node 5 to result.
CHECK THE LEFT CHILD:
currentNode.left = None
No left child exists.
CHECK THE RIGHT CHILD:
currentNode.right = None
No right child exists.
Nothing is added to the queue.
ITERATION 2:
i = 1
Remove the first node:
currentNode = queue.popleft()
currentNode.val = 4
queue = deque([])
CHECK WHETHER THIS IS THE LAST NODE:
1 == 2 - 1
1 == 1
TRUE.
Node 4 is the rightmost node of this level.
Add its value:
result.append(4)
result = [1, 3, 4]
CHECK THE LEFT CHILD:
currentNode.left = None
No left child exists.
CHECK THE RIGHT CHILD:
currentNode.right = None
No right child exists.
Nothing is added to the queue.
LEVEL 2 FINISHED.
Current result:
[1, 3, 4]
The queue is now empty.
The while loop finishes.
FINAL RESULT:
[1, 3, 4]
7. WHY THIS IS BREADTH-FIRST SEARCH
--------------------------------------------------------
BFS means:
BREADTH-FIRST SEARCH.
It visits nodes level by level.
Example:
        1
       / \
      2   3
     / \   \
    4   5   6
BFS visits:
Level 0:
[1]
Level 1:
[2, 3]
Level 2:
[4, 5, 6]
The complete visiting order is:
1, 2, 3, 4, 5, 6
WHY IS BFS USEFUL FOR THIS PROBLEM?
Because the problem asks us to find one visible node
from every level.
BFS naturally separates the tree into levels.
We can identify the last node of each level
without visiting the tree multiple times.
8. WHY DO WE USE levelSize?
--------------------------------------------------------
Consider:
        1
       / \
      2   3
     /     \
    4       5
Initially:
queue = [1]
levelSize = 1
We process node 1.
We add nodes 2 and 3.
Now:
queue = [2, 3]
But we must finish the current level first.
We saved:
levelSize = 1
Therefore, the current for loop stops after processing node 1.
The next while iteration starts.
Now:
levelSize = 2
We process nodes 2 and 3.
This is how we separate levels.
IMPORTANT:
levelSize is a snapshot of the queue size
at the beginning of each level.
It does not change during the current level's for loop.
WHY NOT USE:
for i in range(len(queue)):
Because the queue changes when we add children.
Saving the size first makes the level boundary clear
and prevents processing the next level too early.
9. WHY IS THE LAST NODE THE RIGHTMOST NODE?
--------------------------------------------------------
Our children are added in this order:
1. Left child.
2. Right child.
Example:
        1
       / \
      2   3
     / \ / \
    4  5 6  7
After processing node 1:
queue = [2, 3]
After processing node 2:
queue = [3, 4, 5]
After processing node 3:
queue = [4, 5, 6, 7]
The next level is processed in this order:
4, 5, 6, 7
The final node is:
7
Therefore:
7 is the rightmost node of that level.
This is why:
if i == levelSize - 1:
identifies the rightmost node.
IMPORTANT:
The rightmost visible node does not always have
to be a right child.
Example:
        1
       /
      2
     /
    3
The right side view is:
[1, 2, 3]
Even though every node belongs to the left side,
each one is the only node at its level.
10. TIME COMPLEXITY
--------------------------------------------------------
O(N)
Where:
N = Total number of nodes in the binary tree.
WHY O(N)?
Every node must be processed exactly once.
There are two important operations.
1. OUTER WHILE LOOP
while queue:
The loop continues until all nodes are processed.
2. INNER FOR LOOP
for i in range(levelSize):
The loop processes every node in the current level.
Across all levels:
Total processed nodes = N
Every node is:
1. Removed from the queue once.
2. Checked once.
3. Added to the result at most once.
4. Checked for its left child.
5. Checked for its right child.
Queue operations:
append() = O(1)
popleft() = O(1)
Therefore:
Total time complexity = O(N)
IMPORTANT:
The for loop is inside the while loop.
This does not make the algorithm O(N²).
Why?
Because each node belongs to exactly one level
and is processed exactly once.
TOTAL TIME COMPLEXITY = O(N)
11. SPACE COMPLEXITY
--------------------------------------------------------
O(N)
Where:
N = Total number of nodes in the binary tree.
We use two important data structures.
1. QUEUE
The queue stores nodes waiting to be processed.
The maximum number of nodes in the queue
depends on the maximum width of the tree.
Width means:
The maximum number of nodes at any one level.
Example:
        1
       / \
      2   3
     / \ / \
    4  5 6  7
The last level contains four nodes.
The queue may contain four nodes at once.
In a very wide binary tree:
The queue can contain O(N) nodes.
Therefore:
Queue space = O(N)
2. RESULT LIST
The result contains one value for every level.
In a completely one-sided tree:
There can be N levels.
Therefore:
Result space = O(N)
3. OTHER VARIABLES
We use:
levelSize
i
currentNode
root
These are individual variables.
They use constant extra space.
Therefore:
Other space = O(1)
TOTAL SPACE COMPLEXITY:
Queue = O(N)
Result = O(N)
Other variables = O(1)
Therefore:
SPACE COMPLEXITY = O(N)
IMPORTANT:
If we count only auxiliary working space
and exclude the returned result list:
The queue uses O(W) space, where W is the maximum
width of the tree.
The overall auxiliary space is O(W).
However, the total space including the result is O(N).
12. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: EMPTY TREE
Input:
root = []
Expected:
[]
Reason:
There is no root node.
The function returns an empty list immediately.
EDGE CASE 2: ONE NODE
Input:
root = [5]
Expected:
[5]
Reason:
There is only one level.
Node 5 is the rightmost node.
EDGE CASE 3: ONLY RIGHT CHILDREN
Input:
root = [1, None, 2, None, 3]
Expected:
[1, 2, 3]
Reason:
Every level contains one node.
Every node is visible from the right.
EDGE CASE 4: ONLY LEFT CHILDREN
Input:
root = [1, 2, None, 3]
Expected:
[1, 2, 3]
Reason:
There is no node on the right at any level.
The left-side nodes are visible from the right.
EDGE CASE 5: COMPLETE BINARY TREE
Input:
root = [1, 2, 3, 4, 5, 6, 7]
Expected:
[1, 3, 7]
Reason:
Level 0: 1
Level 1: 3
Level 2: 7
EDGE CASE 6: RIGHTMOST NODE HAS NO RIGHT CHILD
Input:
root = [1, 2, 3, None, 5]
Expected:
[1, 3, 5]
Reason:
At level 2, node 5 is the only node.
It is visible from the right.
EDGE CASE 7: LEFT SUBTREE IS DEEPER
Input:
root = [1, 2, 3, 4, None, None, None, 5]
Expected:
[1, 3, 4, 5]
Reason:
Nodes 4 and 5 are visible because no other nodes
exist to their right at their respective levels.
EDGE CASE 8: ROOT HAS ONLY A RIGHT CHILD
Input:
root = [1, None, 3]
Expected:
[1, 3]
Reason:
Level 0: 1
Level 1: 3
EDGE CASE 9: ROOT HAS ONLY A LEFT CHILD
Input:
root = [1, 2]
Expected:
[1, 2]
Reason:
Both nodes are visible from the right.
EDGE CASE 10: MIXED TREE
Input:
root = [1, 2, 3, None, 5, None, 4]
Expected:
[1, 3, 4]
Reason:
Level 0: 1
Level 1: 3
Level 2: 4
13. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Input:
root = [1, 2, 3, None, 5, None, 4]
Expected:
[1, 3, 4]
Test 2:
Input:
root = []
Expected:
[]
Test 3:
Input:
root = [5]
Expected:
[5]
Test 4:
Input:
root = [1, None, 2, None, 3]
Expected:
[1, 2, 3]
Test 5:
Input:
root = [1, 2, None, 3]
Expected:
[1, 2, 3]
Test 6:
Input:
root = [1, 2, 3, 4, 5, 6, 7]
Expected:
[1, 3, 7]
Test 7:
Input:
root = [1, None, 3]
Expected:
[1, 3]
Test 8:
Input:
root = [1, 2]
Expected:
[1, 2]
Test 9:
Input:
root = [1, 2, 3, None, 5]
Expected:
[1, 3, 5]
Test 10:
Input:
root = [1, 2, 3, 4, None, None, None, 5]
Expected:
[1, 3, 4, 5]
========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand the Binary Tree Right Side View problem.
[ ] I understand what the right side view means.
[ ] I understand why we need one node from every level.
[ ] I understand what a binary tree is.
[ ] I understand what a TreeNode represents.
[ ] I understand what BFS means.
[ ] I understand what level-order traversal means.
[ ] I understand what a queue is.
[ ] I understand FIFO: First In, First Out.
[ ] I understand what deque is.
[ ] I understand why we import deque from collections.
[ ] I understand what append() does.
[ ] I understand what popleft() does.
[ ] I understand why deque is preferable to list pop(0).
[ ] I understand what result stores.
[ ] I understand why we return an empty list for an empty tree.
[ ] I understand why we add the root to the queue first.
[ ] I understand how while queue works.
[ ] I understand how len(queue) works.
[ ] I understand what levelSize represents.
[ ] I understand why we save levelSize before processing a level.
[ ] I understand how range(levelSize) works.
[ ] I understand what i represents.
[ ] I understand what currentNode stores.
[ ] I understand why popleft() removes the first node.
[ ] I understand why i == levelSize - 1 identifies the last node.
[ ] I understand why the last processed node is rightmost.
[ ] I understand what result.append(currentNode.val) does.
[ ] I understand how to check whether a left child exists.
[ ] I understand how to check whether a right child exists.
[ ] I understand why we add the left child before the right child.
[ ] I understand why we do not add None children to the queue.
[ ] I understand why we process one level at a time.
[ ] I understand why BFS is suitable for this problem.
[ ] I understand why every node is processed exactly once.
[ ] I understand why time complexity is O(N).
[ ] I understand why queue space is O(N) in the worst case.
[ ] I understand why the result list uses O(N) space.
[ ] I understand why total space complexity is O(N).
[ ] I understand the difference between O(W) queue space and O(N) total space.
[ ] I can perform the complete dry run without looking.
[ ] I can write the BFS solution without looking.
========================================================
"""

# ------------------------------------------------------
# TREE NODE DEFINITION
# ------------------------------------------------------
# LeetCode already provides TreeNode.
# This definition allows us to run the solution locally.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        # Store the node's value
        self.val = val
        # Store the left child
        self.left = left
        # Store the right child
        self.right = right

# ------------------------------------------------------
# BUILD A BINARY TREE FROM A LEVEL-ORDER LIST
# ------------------------------------------------------
def build_tree(values):
    # Return None if the input list is empty
    if not values or values[0] is None:
        return None
    # Create the root node
    root = TreeNode(values[0])
    # Create a queue to store parent nodes
    queue = deque([root])
    # Track the current position in the input list
    i = 1
    # Continue while parent nodes and input values exist
    while queue and i < len(values):
        # Remove the next parent node
        currentNode = queue.popleft()
        # Check whether a left child value exists
        if i < len(values):
            # Check whether the left child is not None
            if values[i] is not None:
                # Create the left child node
                currentNode.left = TreeNode(values[i])
                # Add the left child to the queue
                queue.append(currentNode.left)
            # Move to the next input position
            i += 1
        # Check whether a right child value exists
        if i < len(values):
            # Check whether the right child is not None
            if values[i] is not None:
                # Create the right child node
                currentNode.right = TreeNode(values[i])
                # Add the right child to the queue
                queue.append(currentNode.right)
            # Move to the next input position
            i += 1
    # Return the completed binary tree
    return root

# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------
solution = Solution()
test_cases = [
    ([1, 2, 3, None, 5, None, 4], [1, 3, 4]),
    ([], []),
    ([5], [5]),
    ([1, None, 2, None, 3], [1, 2, 3]),
    ([1, 2, None, 3], [1, 2, 3]),
    ([1, 2, 3, 4, 5, 6, 7], [1, 3, 7]),
    ([1, None, 3], [1, 3]),
    ([1, 2], [1, 2]),
    ([1, 2, 3, None, 5], [1, 3, 5]),
    ([1, 2, 3, 4, None, None, None, 5], [1, 3, 4, 5])
]
passed = 0
print("BINARY TREE RIGHT SIDE VIEW - TEST RESULTS")
print("----------------------------------------------")
for values, expected in test_cases:
    # Build the binary tree from the input list
    root = build_tree(values)
    # Run the right side view solution
    result = solution.rightSideView(root)
    # Display the input
    print("Input:", values)
    # Display the expected output
    print("Expected:", expected)
    # Display the actual output
    print("Actual:", result)
    # Compare the actual result with the expected result
    if result == expected:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("----------------------------------------------")
# Display the final test results
print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")
