"""
========================================================
PROBLEM: COUNT GOOD NODES IN BINARY TREE
TOPIC: BINARY TREE + DEPTH-FIRST SEARCH (DFS) + STACK
APPROACH: ITERATIVE DFS USING A STACK
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given the root of a binary tree:
A node is called a GOOD NODE if there are no nodes with a
greater value between the root and that node.
In simple words:
A node is good if its value is greater than or equal to
every previous node's value on the path from the root.
IMPORTANT:
We only compare nodes along the path from the root.
We do not compare a node with every node in the tree.
Return the total number of good nodes in the binary tree.
EXAMPLE:
          3
         / \
        1   4
       /   / \
      3   1   5
Good nodes:
3 = GOOD because it is the root.
1 = NOT GOOD because 3 is greater than 1.
4 = GOOD because 4 is greater than 3.
3 = GOOD because 3 is equal to the maximum value on its path.
1 = NOT GOOD because 4 is greater than 1.
5 = GOOD because 5 is greater than 4.
Total good nodes = 4
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
root = [3, 1, 4, 3, None, 1, 5]
Output:
4
Explanation:
The good nodes are:
3, 4, 3, 5
Total = 4
Example 2:
Input:
root = [3, 3, None, 4, 2]
Output:
3
Explanation:
The good nodes are:
3, 3, 4
The second node has value 3.
It is good because it is equal to the maximum value
on its path.
The node with value 2 is not good because 4 is greater.
Total = 3
Example 3:
Input:
root = [1]
Output:
1
Explanation:
The root is always a good node because there are no
previous nodes on its path.
Total = 1
3. MY APPROACH: ITERATIVE DFS USING A STACK
--------------------------------------------------------
I use one main data structure:
1. STACK
The stack stores two things:
1. The current tree node.
2. The maximum value encountered from the root to that node.
IMPORTANT:
We store both the node and its maximum value together.
Why?
Because every node has its own path from the root.
The maximum value on the left path might be different
from the maximum value on the right path.
We must keep these paths separate.
MY STEPS:
1. Check whether the root is None.
2. If the root is None, return 0.
3. Create a variable called goodCount and initialize it to 0.
4. Create an empty stack.
5. Push the root and its value onto the stack.
6. Continue while the stack is not empty.
7. Pop one node and its maximum value from the stack.
8. Check whether the current node's value is greater than
   or equal to the maximum value on its path.
9. If it is:
   a. Increase goodCount by 1.
   b. Update maxSoFar to the current node's value.
10. If the current node has a left child:
    Push the left child and maxSoFar onto the stack.
11. If the current node has a right child:
    Push the right child and maxSoFar onto the stack.
12. Continue until the stack is empty.
13. Return goodCount.
WHY ITERATIVE DFS?
The Java solution uses recursive function calls.
We can achieve the same result using a stack.
Instead of allowing Python to manage the recursive calls,
we manage the traversal ourselves.
The stack helps us remember which nodes still need processing.
IMPORTANT:
We use DFS (Depth-First Search).
DFS explores one branch of the tree before moving to
another branch.
4. PYTHON SOLUTION
--------------------------------------------------------
"""
class Solution:
    def goodNodes(self, root: Optional[TreeNode]) -> int:
        # Return zero if the tree is empty
        if root is None:
            return 0
        # Store the total number of good nodes
        goodCount = 0
        # Create a stack storing nodes and maximum values
        stack = [(root, root.val)]
        # Continue until every node has been processed
        while stack:
            # Remove the current node and its path maximum
            node, maxSoFar = stack.pop()
            # Check whether the current node is good
            if node.val >= maxSoFar:
                # Increase the number of good nodes
                goodCount += 1
            # Update the maximum value on the current path
            maxSoFar = max(maxSoFar, node.val)
            # Add the left child and its path maximum
            if node.left:
                stack.append((node.left, maxSoFar))
            # Add the right child and its path maximum
            if node.right:
                stack.append((node.right, maxSoFar))
        # Return the total number of good nodes
        return goodCount
"""
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
class Solution:
Creates a class called Solution.
LeetCode commonly uses this class structure.
def goodNodes(self, root: Optional[TreeNode]) -> int:
Creates a function called goodNodes.
self:
Refers to the current object of the class.
root:
Represents the root node of the binary tree.
Optional[TreeNode]:
Means root can contain a TreeNode or None.
-> int:
Means the function returns an integer.
A. HANDLE AN EMPTY TREE
--------------------------------------------------------
if root is None:
    return 0
Checks whether the tree is empty.
If root is None:
There are no nodes to process.
Therefore:
The number of good nodes is zero.
Example:
root = None
Output:
0
WHY DO WE CHECK THIS FIRST?
Because we cannot access:
root.val
if root is None.
B. INITIALIZE THE GOOD NODE COUNTER
--------------------------------------------------------
goodCount = 0
Creates a variable called goodCount.
It stores the total number of good nodes found so far.
Why start with zero?
Because we have not visited any nodes yet.
Example:
goodCount = 0
When we find the root:
goodCount = 1
When we find another good node:
goodCount = 2
We continue increasing this variable whenever we find
another good node.
C. CREATE THE STACK
--------------------------------------------------------
stack = [(root, root.val)]
Creates a stack containing one tuple.
Let's understand the structure.
A tuple is a collection of values.
Example:
(root, root.val)
Contains two values:
1. root
2. root.val
The first value is the tree node.
The second value is the maximum value encountered
on the path from the root to that node.
WHY DO WE START WITH root.val?
Because the root is the first node on its own path.
There are no previous nodes.
Therefore, the maximum value on the root's path
is simply its own value.
Example:
       3
Initial stack:
[(root, 3)]
This means:
Current node = 3
Maximum so far = 3
IMPORTANT:
We do not store only the tree nodes.
We store:
(node, maxSoFar)
This is the most important design decision in our
iterative solution.
D. CONTINUE WHILE THE STACK IS NOT EMPTY
--------------------------------------------------------
while stack:
Checks whether the stack contains elements.
In Python:
An empty list is False.
A non-empty list is True.
Example:
stack = [(root, 3)]
The condition is True.
The algorithm continues.
When:
stack = []
The condition is False.
The loop stops.
WHY?
Because every node has been processed.
E. POP THE NODE AND ITS MAXIMUM VALUE
--------------------------------------------------------
node, maxSoFar = stack.pop()
This line performs two operations.
PART 1:
stack.pop()
Removes and returns the last element from the stack.
Remember:
A stack follows LIFO:
LAST IN, FIRST OUT.
PART 2:
node, maxSoFar = ...
Unpacks the tuple into two variables.
Example:
stack = [(root, 3), (left, 3)]
After:
node, maxSoFar = stack.pop()
We get:
node = left
maxSoFar = 3
The remaining stack is:
[(root, 3)]
IMPORTANT:
The current node and its path maximum must stay together.
We need both values to determine whether the node is good.
F. CHECK WHETHER THE CURRENT NODE IS GOOD
--------------------------------------------------------
if node.val >= maxSoFar:
This is the MOST IMPORTANT CONDITION.
It checks whether the current node's value is greater
than or equal to the maximum value on its path.
Let's understand the comparison.
Example 1:
maxSoFar = 3
node.val = 4
Comparison:
4 >= 3
TRUE.
The current node is GOOD.
Example 2:
maxSoFar = 4
node.val = 2
Comparison:
2 >= 4
FALSE.
The current node is NOT GOOD.
WHY DO WE USE >= INSTEAD OF >?
Because equal values are also allowed.
Example:
      3
     /
    3
The second node has the same value as the root.
There is no node with a greater value on its path.
Therefore, both nodes are good.
If we used only >:
3 > 3
The result would be False.
That would be incorrect.
G. INCREASE THE GOOD NODE COUNTER
--------------------------------------------------------
goodCount += 1
This line increases the counter by one.
It is equivalent to:
goodCount = goodCount + 1
Example:
goodCount = 2
After:
goodCount += 1
goodCount = 3
IMPORTANT:
We execute this line only when the current node is good.
If the node is not good, the counter remains unchanged.
H. UPDATE THE MAXIMUM VALUE
--------------------------------------------------------
maxSoFar = max(maxSoFar, node.val)
This line updates the maximum value encountered
on the current path.
Python's max() function returns the larger value.
Example 1:
maxSoFar = 3
node.val = 4
maxSoFar = max(3, 4)
Result:
maxSoFar = 4
Example 2:
maxSoFar = 4
node.val = 2
maxSoFar = max(4, 2)
Result:
maxSoFar = 4
The maximum remains 4.
WHY IS THIS IMPORTANT?
Because the children of the current node must know
the maximum value encountered on their path.
Example:
       3
      /
     4
    /
   2
When we reach node 4:
maxSoFar = 4
When we visit node 2:
maxSoFar = 4
Therefore:
2 >= 4
FALSE.
Node 2 is not good.
IMPORTANT:
We update maxSoFar before pushing the children.
This ensures that both children receive the correct
maximum value from their path.
I. CHECK THE LEFT CHILD
--------------------------------------------------------
if node.left:
Checks whether the current node has a left child.
If node.left is not None:
The condition is True.
If node.left is None:
The condition is False.
Example:
       3
      /
     1
The node with value 3 has a left child.
Therefore:
node.left
contains the node with value 1.
J. PUSH THE LEFT CHILD
--------------------------------------------------------
stack.append((node.left, maxSoFar))
Adds the left child and its maximum path value
to the stack.
Let's understand the tuple.
(node.left, maxSoFar)
Contains:
1. The left child.
2. The maximum value encountered from the root
   to the current node.
Example:
       3
      /
     1
When processing node 3:
maxSoFar = 3
We push:
(leftNode, 3)
This means:
Current node to process = 1
Maximum on its path = 3
When we eventually process node 1:
1 >= 3
FALSE.
Therefore, node 1 is not good.
K. CHECK THE RIGHT CHILD
--------------------------------------------------------
if node.right:
Checks whether the current node has a right child.
If a right child exists:
The condition is True.
Otherwise:
The condition is False.
L. PUSH THE RIGHT CHILD
--------------------------------------------------------
stack.append((node.right, maxSoFar))
Adds the right child and its path maximum to the stack.
Example:
       3
        \
         4
When processing node 3:
maxSoFar = 3
We push:
(rightNode, 3)
When we process node 4:
4 >= 3
TRUE.
Node 4 is good.
IMPORTANT:
Both children receive the same maximum value from
their current parent.
However, their future maximum values can become
different as they move down separate branches.
M. RETURN THE RESULT
--------------------------------------------------------
return goodCount
Returns the total number of good nodes.
The loop finishes only when the stack becomes empty.
At that point, every node has been processed.
6. COMPLETE DRY RUN
--------------------------------------------------------
Input tree:
          3
         / \
        1   4
       /   / \
      3   1   5
Expected output:
4
INITIAL STATE:
goodCount = 0
stack = [(3, 3)]
The tuple means:
Node = 3
maxSoFar = 3
ITERATION 1:
Pop:
node = 3
maxSoFar = 3
Check:
node.val >= maxSoFar
3 >= 3
TRUE.
Node 3 is GOOD.
Update:
goodCount = 1
Update maximum:
maxSoFar = max(3, 3)
maxSoFar = 3
Check left child:
Node 1 exists.
Push:
(1, 3)
Check right child:
Node 4 exists.
Push:
(4, 3)
Stack:
[(1, 3), (4, 3)]
ITERATION 2:
Pop:
node = 4
maxSoFar = 3
Check:
4 >= 3
TRUE.
Node 4 is GOOD.
Update:
goodCount = 2
Update maximum:
maxSoFar = max(3, 4)
maxSoFar = 4
Check left child:
Node 1 exists.
Push:
(1, 4)
Check right child:
Node 5 exists.
Push:
(5, 4)
Stack:
[(1, 3), (1, 4), (5, 4)]
ITERATION 3:
Pop:
node = 5
maxSoFar = 4
Check:
5 >= 4
TRUE.
Node 5 is GOOD.
Update:
goodCount = 3
Update maximum:
maxSoFar = max(4, 5)
maxSoFar = 5
Node 5 has no children.
Nothing is pushed.
Stack:
[(1, 3), (1, 4)]
ITERATION 4:
Pop:
node = 1
maxSoFar = 4
Check:
1 >= 4
FALSE.
Node 1 is NOT GOOD.
goodCount remains:
goodCount = 3
Update maximum:
maxSoFar = max(4, 1)
maxSoFar = 4
Node 1 has no children.
Nothing is pushed.
Stack:
[(1, 3)]
ITERATION 5:
Pop:
node = 1
maxSoFar = 3
Check:
1 >= 3
FALSE.
Node 1 is NOT GOOD.
goodCount remains:
goodCount = 3
Update maximum:
maxSoFar = max(3, 1)
maxSoFar = 3
Left child exists.
Push:
(3, 3)
Stack:
[(3, 3)]
ITERATION 6:
Pop:
node = 3
maxSoFar = 3
Check:
3 >= 3
TRUE.
Node 3 is GOOD.
Update:
goodCount = 4
Update maximum:
maxSoFar = max(3, 3)
maxSoFar = 3
Node 3 has no children.
Nothing is pushed.
Stack:
[]
The stack is empty.
The while loop finishes.
FINAL RESULT:
goodCount = 4
Output:
4
7. WHY THIS IS ITERATIVE DFS
--------------------------------------------------------
DFS means:
DEPTH-FIRST SEARCH.
It explores one branch of a tree before moving
to another branch.
Our algorithm uses a stack to control the traversal.
Remember:
A stack follows LIFO:
LAST IN, FIRST OUT.
Example:
       3
      / \
     1   4
When processing node 3:
We first push the left child:
(1, 3)
Then push the right child:
(4, 3)
Stack:
[(1, 3), (4, 3)]
Because a stack follows LIFO:
Node 4 is processed first.
Then node 1 is processed.
This is still DFS.
IMPORTANT:
The order of visiting left and right children does not
change the final answer.
We could push the right child first and the left child
second.
The left child would then be processed first.
Both approaches are correct.
WHY IS THE STACK USEFUL?
1. It stores nodes waiting to be processed.
2. It stores the maximum value for each node's path.
3. It avoids recursive function calls.
4. It gives us direct control over the traversal.
8. HOW THIS PYTHON SOLUTION REPLACES THE JAVA RECURSION
--------------------------------------------------------
The Java solution uses:
return countGoodNodes(root, Integer.MIN_VALUE);
Then it calls:
countGoodNodes(node.left, maxSoFar)
and:
countGoodNodes(node.right, maxSoFar)
These are recursive calls.
Each recursive call processes a child and passes
the updated maximum value.
Our Python solution replaces those recursive calls
with stack operations.
JAVA RECURSION:
countGoodNodes(node.left, maxSoFar)
PYTHON ITERATIVE:
stack.append((node.left, maxSoFar))
JAVA RECURSION:
countGoodNodes(node.right, maxSoFar)
PYTHON ITERATIVE:
stack.append((node.right, maxSoFar))
JAVA RECURSION:
The recursive call returns when the current node
and its descendants have been processed.
PYTHON ITERATIVE:
The while loop continues until the stack is empty.
IMPORTANT:
Both approaches maintain the same essential information:
Current node + Maximum value on its path.
The difference is how we manage the traversal.
Recursion uses the function call stack.
Our iterative solution uses an explicit Python list.
9. TIME COMPLEXITY
--------------------------------------------------------
O(N)
Where:
N = Total number of nodes in the binary tree.
WHY?
Every node must be visited to determine whether
it is a good node.
For each node, we perform a constant number of operations:
1. Pop the node from the stack.
2. Compare its value with maxSoFar.
3. Possibly increase goodCount.
4. Update maxSoFar.
5. Check its left child.
6. Check its right child.
7. Push existing children.
These operations take O(1) time per node.
Every node is pushed onto the stack at most once.
Every node is popped from the stack exactly once.
Therefore:
Total operations are proportional to N.
TIME COMPLEXITY = O(N)
10. SPACE COMPLEXITY
--------------------------------------------------------
O(N) in the worst case.
WHY?
The stack stores nodes that are waiting to be processed.
Consider a completely one-sided tree:
1
 \
  2
   \
    3
     \
      4
Only one child is added at each step.
The stack contains approximately one element at a time.
However, consider a very wide tree:
             1
           /   \
          2     3
         / \   / \
        4   5 6   7
While processing nodes, the stack can hold many
unprocessed nodes.
In the worst case, the stack can contain O(N) entries.
Each entry stores:
1. A reference to a tree node.
2. An integer representing the maximum path value.
Therefore:
STACK SPACE = O(N)
Other variables:
goodCount
node
maxSoFar
These require O(1) additional space.
TOTAL SPACE COMPLEXITY = O(N)
IMPORTANT:
Our iterative solution avoids the risk of hitting
Python's recursion depth limit on a very deep tree.
However, it still uses memory for the explicit stack.
11. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: EMPTY TREE
Input:
root = None
Expected:
0
Reason:
There are no nodes.
EDGE CASE 2: ONE NODE
Input:
root = [5]
Expected:
1
Reason:
The root is always good.
EDGE CASE 3: ALL NODES HAVE INCREASING VALUES
Input:
root = [1, 2, 3, 4]
Tree:
    1
     \
      2
       \
        3
         \
          4
Expected:
4
Reason:
Every node is greater than the previous maximum.
All nodes are good.
EDGE CASE 4: ALL NODES HAVE DECREASING VALUES
Input:
root = [5, 4, 3, 2]
Tree:
    5
     \
      4
       \
        3
         \
          2
Expected:
1
Reason:
Only the root is good.
Every other node is smaller than 5.
EDGE CASE 5: ALL NODES HAVE THE SAME VALUE
Input:
root = [3, 3, 3, 3]
Expected:
4
Reason:
Every node is equal to the maximum value on its path.
The condition >= correctly identifies all nodes as good.
EDGE CASE 6: NEGATIVE VALUES
Input:
root = [-5, -8, -2]
Expected:
2
Reason:
The root -5 is good.
The node -8 is not good because -5 is greater.
The node -2 is good because -2 is greater than -5.
Total = 2
EDGE CASE 7: NEGATIVE ROOT WITH A GREATER CHILD
Input:
root = [-10, -5, -15]
Expected:
2
Reason:
-10 is good.
-5 is good because -5 is greater than -10.
-15 is not good because -10 is greater.
Total = 2
EDGE CASE 8: DUPLICATE VALUES
Input:
root = [3, 3, 4, 3, 4]
Expected:
5
Reason:
The root 3 is good.
The left child 3 is good.
The right child 4 is good.
The left grandchild 3 is good because it is equal
to the maximum value on its path.
The right grandchild 4 is good because it is equal
to the maximum value on its path.
Total = 5
12. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Input:
root = [3, 1, 4, 3, None, 1, 5]
Expected:
4
Test 2:
Input:
root = [3, 3, None, 4, 2]
Expected:
3
Test 3:
Input:
root = [1]
Expected:
1
Test 4:
Input:
root = None
Expected:
0
Test 5:
Input:
root = [5, 4, 3, 2]
Expected:
1
Test 6:
Input:
root = [1, 2, 3, 4]
Expected:
4
Test 7:
Input:
root = [3, 3, 3, 3]
Expected:
4
Test 8:
Input:
root = [-5, -8, -2]
Expected:
2
Test 9:
Input:
root = [-10, -5, -15]
Expected:
2
Test 10:
Input:
root = [3, 3, 4, 3, 4]
Expected:
5
========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand what a good node is.
[ ] I understand why the root is always good.
[ ] I understand that we compare values only along the
    path from the root to the current node.
[ ] I understand why we use DFS.
[ ] I understand what an iterative DFS is.
[ ] I understand what a stack is.
[ ] I understand LIFO: Last In, First Out.
[ ] I understand why we store (node, maxSoFar).
[ ] I understand what a tuple is.
[ ] I understand how stack.append() works.
[ ] I understand how stack.pop() works.
[ ] I understand how tuple unpacking works.
[ ] I understand why we check root is None.
[ ] I understand what goodCount stores.
[ ] I understand why we use >= instead of >.
[ ] I understand why equal values are good.
[ ] I understand how max() updates maxSoFar.
[ ] I understand why we update maxSoFar before
    pushing the children.
[ ] I understand how node.left works.
[ ] I understand how node.right works.
[ ] I understand how both children inherit maxSoFar.
[ ] I understand why the left and right paths are separate.
[ ] I understand how the while loop controls DFS.
[ ] I understand how the iterative solution replaces
    the Java recursive calls.
[ ] I understand why every node is pushed once.
[ ] I understand why every node is popped once.
[ ] I understand why time complexity is O(N).
[ ] I understand why space complexity is O(N).
[ ] I understand why iterative DFS avoids recursion
    depth limitations.
[ ] I can write this solution without looking.
========================================================
"""
from collections import deque
from typing import Optional

class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: Optional["TreeNode"] = None,
        right: Optional["TreeNode"] = None
    ):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def goodNodes(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        goodCount = 0
        stack = [(root, root.val)]
        while stack:
            node, maxSoFar = stack.pop()
            if node.val >= maxSoFar:
                goodCount += 1
            maxSoFar = max(maxSoFar, node.val)
            if node.left:
                stack.append((node.left, maxSoFar))
            if node.right:
                stack.append((node.right, maxSoFar))
        return goodCount

def buildTree(values: list[Optional[int]]) -> Optional[TreeNode]:
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root

solution = Solution()
test_cases = [
    ([3, 1, 4, 3, None, 1, 5], 4),
    ([3, 3, None, 4, 2], 3),
    ([1], 1),
    ([], 0),
    ([5, 4, 3, 2], 1),
    ([1, 2, 3, 4], 4),
    ([3, 3, 3, 3], 4),
    ([-5, -8, -2], 2),
    ([-10, -5, -15], 2),
    ([3, 3, 4, 3, 4], 5)
]
passed = 0
print("COUNT GOOD NODES IN BINARY TREE - TEST RESULTS")
print("------------------------------------------------")
for values, expected in test_cases:
    root = buildTree(values)
    result = solution.goodNodes(root)
    print("Input:", values)
    print("Expected:", expected)
    print("Actual:", result)
    if result == expected:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("------------------------------------------------")
print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")
