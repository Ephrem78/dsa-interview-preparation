
"""
========================================================
PROBLEM: VALIDATE BINARY SEARCH TREE
TOPIC: BINARY TREE
APPROACH: ITERATIVE INORDER TRAVERSAL USING STACK
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given the root of a binary tree:
Determine whether the tree is a valid Binary Search Tree (BST).
A valid BST follows three important rules:
1. Every node in the LEFT subtree must contain a value
   smaller than the current node's value.
2. Every node in the RIGHT subtree must contain a value
   greater than the current node's value.
3. Both the left and right subtrees must also follow
   the Binary Search Tree rules.
IMPORTANT:
Values must be strictly increasing when we visit the
nodes using inorder traversal.
This means:
LEFT -> ROOT -> RIGHT
Example:
       2
      / \
     1   3
Inorder traversal:
1 -> 2 -> 3
The values are strictly increasing.
Therefore:
This is a valid BST.
IMPORTANT:
Duplicate values are NOT allowed in a valid BST.
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
root = [2, 1, 3]
Tree:
       2
      / \
     1   3
Inorder traversal:
1 -> 2 -> 3
Output:
True
Explanation:
1 < 2 < 3
Every value follows the BST rules.
Therefore:
The tree is a valid BST.
Example 2:
Input:
root = [5, 1, 4, None, None, 3, 6]
Tree:
       5
      / \
     1   4
        / \
       3   6
Inorder traversal:
1 -> 5 -> 3 -> 4 -> 6
Output:
False
Explanation:
After visiting 5, we visit 3.
But:
3 < 5
The inorder values are not strictly increasing.
Therefore:
The tree is not a valid BST.
Example 3:
Input:
root = [2, 2, 2]
Tree:
       2
      / \
     2   2
Output:
False
Explanation:
Duplicate values are not allowed.
Therefore:
This is not a valid BST.
3. MY APPROACH: ITERATIVE INORDER TRAVERSAL
--------------------------------------------------------
I use two main variables/data structures:
1. STACK
2. PREV
STACK:
Stores tree nodes that we have visited but have not
finished processing.
PREV:
Stores the value of the previously visited node.
IMPORTANT:
We use an iterative approach.
This means:
We do not use recursion.
We use a while loop and an explicit stack.
MY STEPS:
1. Create an empty stack.
2. Initialize prev to None.
3. Set current to the root.
4. Continue while current is not None or the stack
   is not empty.
5. Move as far LEFT as possible.
6. Push each node onto the stack.
7. Pop the top node from the stack.
8. Compare its value with prev.
9. If the current value is less than or equal to prev,
   return False.
10. Update prev with the current node's value.
11. Move to the RIGHT child.
12. Continue until every node has been processed.
13. Return True if no invalid order is found.
WHY DOES INORDER TRAVERSAL WORK?
A Binary Search Tree follows this order:
LEFT -> ROOT -> RIGHT
For a valid BST:
Every value in the left subtree must be smaller.
Every value in the right subtree must be greater.
Therefore, visiting all nodes using inorder traversal
must produce strictly increasing values.
Example:
       5
      / \
     3   7
    / \ / \
   2  4 6  8
Inorder traversal:
2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8
Every value is greater than the previous value.
Therefore:
The tree is a valid BST.
4. PYTHON SOLUTION
--------------------------------------------------------
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        stack = []
        prev = None
        current = root
        while current or stack:
            while current:
                stack.append(current)
                current = current.left
            current = stack.pop()
            if prev is not None and current.val <= prev:
                return False
            prev = current.val
            current = current.right
        return True
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
class Solution:
Creates a class called Solution.
LeetCode commonly uses this class structure.
def isValidBST(self, root: Optional[TreeNode]) -> bool:
Creates a function called isValidBST.
self:
Refers to the current object of the class.
root:
Represents the root node of the binary tree.
Optional[TreeNode]:
Means root can contain a TreeNode or None.
-> bool:
Means the function returns a Boolean value.
Boolean values:
True or False.
A. CREATE THE STACK
--------------------------------------------------------
stack = []
Creates an empty Python list.
We use this list as a stack.
A stack follows LIFO:
LAST IN, FIRST OUT.
Python provides two important stack operations:
append() = Push an element onto the stack.
pop() = Remove and return the last element.
IMPORTANT:
We store TREE NODES inside the stack.
We do not store their values directly.
Example:
       5
      /
     3
    /
   2
After visiting the left side:
stack = [5, 3, 2]
The last element is the top of the stack.
stack[-1] represents node 2.
WHY DO WE USE A STACK?
Because we want to perform inorder traversal
without recursion.
The stack remembers the parent nodes while we
move down the left side of the tree.
B. INITIALIZE PREV
--------------------------------------------------------
prev = None
Creates a variable called prev.
It stores the value of the previously visited node.
Why start with None?
Because we have not visited any node yet.
Example:
Before visiting the first node:
prev = None
After visiting node 2:
prev = 2
After visiting node 3:
prev = 3
After visiting node 5:
prev = 5
IMPORTANT:
We compare every new node with the previous node.
For a valid BST:
current.val must always be greater than prev.
C. INITIALIZE CURRENT
--------------------------------------------------------
current = root
Creates a variable called current.
It points to the node we are currently processing.
Initially:
current = root
Example:
       5
      / \
     3   7
current points to node 5.
We use current to move through the tree.
D. START THE WHILE LOOP
--------------------------------------------------------
while current or stack:
This loop continues while at least one of these
conditions is True.
PART 1:
current
Checks whether current is not None.
If current contains a node:
The condition is True.
If current is None:
The condition is False.
PART 2:
stack
Checks whether the stack is not empty.
If the stack contains nodes:
The condition is True.
If the stack is empty:
The condition is False.
WHY DO WE NEED BOTH CONDITIONS?
Because sometimes current becomes None when we reach
the end of the left side.
However, we may still have parent nodes waiting
inside the stack.
We must process those nodes.
Example:
       5
      /
     3
    /
   2
After reaching the leftmost node:
current = None
But:
stack = [5, 3, 2]
The stack is not empty.
Therefore:
The while loop continues.
E. MOVE AS FAR LEFT AS POSSIBLE
--------------------------------------------------------
while current:
This is the inner while loop.
It continues while current is not None.
Our goal:
Visit the leftmost node first.
Example:
       5
      /
     3
    /
   2
Initially:
current = 5
FIRST ITERATION:
Push node 5:
stack = [5]
Move left:
current = 3
SECOND ITERATION:
Push node 3:
stack = [5, 3]
Move left:
current = 2
THIRD ITERATION:
Push node 2:
stack = [5, 3, 2]
Move left:
current = None
The inner while loop stops.
IMPORTANT:
We have not processed the node values yet.
We have only pushed the nodes onto the stack.
F. PUSH THE CURRENT NODE
--------------------------------------------------------
stack.append(current)
Adds the current node to the top of the stack.
Example:
stack = [5, 3]
current = 2
After:
stack.append(current)
stack = [5, 3, 2]
WHY DO WE PUSH THE NODE?
Because we need to remember it.
After reaching the leftmost node, we start processing
the nodes from the stack.
G. MOVE TO THE LEFT CHILD
--------------------------------------------------------
current = current.left
Moves current to its left child.
Example:
       5
      /
     3
    /
   2
If:
current = 5
Then:
current = current.left
Now:
current = 3
We continue moving left until current becomes None.
WHY?
Because inorder traversal always visits:
LEFT -> ROOT -> RIGHT
Therefore, we must finish the left subtree first.
H. POP THE TOP NODE
--------------------------------------------------------
current = stack.pop()
Removes and returns the last node from the stack.
Example:
stack = [5, 3, 2]
After:
current = stack.pop()
current = 2
stack = [5, 3]
IMPORTANT:
Now we are processing node 2.
This is the first node in our inorder traversal.
I. COMPARE THE CURRENT VALUE WITH PREV
--------------------------------------------------------
if prev is not None and current.val <= prev:
    return False
THIS IS THE MOST IMPORTANT CONDITION IN THE ALGORITHM.
Let's understand each part.
PART 1:
prev is not None
Checks whether we have already visited a node.
Why?
Because the first node has no previous node.
Therefore, we cannot compare the first node with
a previous value.
PART 2:
current.val
Gets the value of the current node.
Example:
current.val = 3
PART 3:
current.val <= prev
Checks whether the current value is smaller than
or equal to the previous value.
For a valid BST:
current.val must be greater than prev.
Example 1:
prev = 2
current.val = 3
Comparison:
3 <= 2
Result:
False
This is correct.
Example 2:
prev = 5
current.val = 3
Comparison:
3 <= 5
Result:
True
The inorder sequence is not increasing.
Therefore:
Return False.
WHY DO WE USE <= INSTEAD OF <?
Because duplicate values are not allowed in a BST.
Example:
       2
      / \
     2   3
Inorder traversal:
2 -> 2 -> 3
Comparison:
2 <= 2
Result:
True.
Therefore:
The tree is invalid.
IMPORTANT:
Using only < would allow duplicate values.
J. UPDATE PREV
--------------------------------------------------------
prev = current.val
Updates prev with the current node's value.
Why?
Because the current node becomes the previous node
for the next comparison.
Example:
First node:
current.val = 2
prev = 2
Second node:
current.val = 3
prev = 3
Third node:
current.val = 5
prev = 5
The variable always remembers the last visited value.
K. MOVE TO THE RIGHT CHILD
--------------------------------------------------------
current = current.right
Moves current to its right child.
Example:
       5
      / \
     3   7
After processing node 5:
current = current.right
Now:
current = 7
WHY DO WE MOVE RIGHT?
Because inorder traversal follows:
LEFT -> ROOT -> RIGHT
We have already processed the left subtree and root.
Now we process the right subtree.
IMPORTANT:
The next iteration of the outer while loop will
move as far left as possible again.
L. RETURN TRUE
--------------------------------------------------------
return True
If the algorithm processes every node without finding
an invalid inorder sequence, the tree is a valid BST.
Therefore:
return True
IMPORTANT:
We only return True after all nodes have been checked.
6. COMPLETE DRY RUN
--------------------------------------------------------
Input:
root = [2, 1, 3]
Tree:
       2
      / \
     1   3
INITIAL STATE:
stack = []
prev = None
current = 2
ITERATION 1:
MOVE LEFT.
current = 2
Push node 2:
stack = [2]
Move left:
current = 1
Push node 1:
stack = [2, 1]
Move left:
current = None
The inner while loop stops.
POP NODE:
current = stack.pop()
current = 1
stack = [2]
COMPARE:
prev = None
current.val = 1
Condition:
prev is not None
FALSE.
We do not return False.
UPDATE:
prev = current.val
prev = 1
MOVE RIGHT:
current = current.right
Node 1 has no right child.
current = None
ITERATION 2:
Outer while loop:
current = None
stack = [2]
The stack is not empty.
Therefore, continue.
POP NODE:
current = stack.pop()
current = 2
stack = []
COMPARE:
prev = 1
current.val = 2
Condition:
2 <= 1
FALSE.
The current value is greater than prev.
UPDATE:
prev = 2
MOVE RIGHT:
current = current.right
current = 3
ITERATION 3:
Outer while loop:
current = 3
The current node exists.
MOVE LEFT:
Node 3 has no left child.
current = None
POP NODE:
current = stack.pop()
current = 3
stack = []
COMPARE:
prev = 2
current.val = 3
Condition:
3 <= 2
FALSE.
The current value is greater than prev.
UPDATE:
prev = 3
MOVE RIGHT:
current = current.right
current = None
ITERATION 4:
Outer while loop:
current = None
stack = []
Both conditions are False.
The loop finishes.
FINAL INORDER TRAVERSAL:
1 -> 2 -> 3
Every value is strictly greater than the previous value.
FINAL RESULT:
return True
The tree is a valid BST.
7. DRY RUN OF AN INVALID BST
--------------------------------------------------------
Input:
root = [5, 1, 4, None, None, 3, 6]
Tree:
       5
      / \
     1   4
        / \
       3   6
INITIAL STATE:
stack = []
prev = None
current = 5
FIRST NODE:
Move left and visit node 1.
Inorder traversal:
1
prev = 1
SECOND NODE:
Visit node 5.
Compare:
5 <= 1
FALSE.
Update:
prev = 5
THIRD NODE:
Move right from node 5.
Visit node 4's left child first.
current = 3
Compare:
3 <= 5
TRUE.
The condition is satisfied.
Therefore:
return False
FINAL INORDER SEQUENCE:
1 -> 5 -> 3
The sequence is not strictly increasing.
FINAL RESULT:
False
The tree is not a valid BST.
IMPORTANT:
We do not need to visit the remaining nodes after
finding an invalid comparison.
We can immediately return False.
8. WHY THIS IS ITERATIVE INORDER TRAVERSAL
--------------------------------------------------------
There are two ways to perform inorder traversal.
1. RECURSIVE INORDER TRAVERSAL
2. ITERATIVE INORDER TRAVERSAL
Your original Java code uses recursion:
inOrder(root.left)
inOrder(root.right)
Python can also use recursion.
However, recursion uses the function call stack.
Our Python solution uses:
stack = []
And:
stack.append(current)
stack.pop()
This means we manage the traversal stack ourselves.
IMPORTANT:
We do not call the function again.
We use while loops to control the traversal.
Therefore:
This is an ITERATIVE solution.
WHY IS THIS USEFUL?
A very deep binary tree can cause recursion depth
problems in Python.
The iterative approach avoids Python's recursion
depth limit.
9. TIME COMPLEXITY
--------------------------------------------------------
O(N)
Where:
N = Number of nodes in the binary tree.
There are three important operations.
1. OUTER WHILE LOOP
while current or stack:
The loop continues until every node has been processed.
2. INNER WHILE LOOP
while current:
This loop moves down the left side of the tree.
It may execute several times during one outer iteration.
3. STACK OPERATIONS
stack.append(current)
Every node is pushed onto the stack exactly once.
stack.pop()
Every node is popped from the stack exactly once.
IMPORTANT:
The inner while loop is inside the outer while loop.
It may look like O(N²).
But it is NOT O(N²).
WHY?
Every node can only be:
1. Pushed once.
2. Popped once.
3. Compared once.
Even though the inner while loop can run many times,
each node is processed only a constant number of times.
Therefore:
TOTAL TIME COMPLEXITY = O(N)
10. SPACE COMPLEXITY
--------------------------------------------------------
O(N)
Where:
N = Number of nodes in the binary tree.
1. STACK
The stack stores nodes while we move down the tree.
In the worst case, the tree can be completely skewed.
Example:
       1
        \
         2
          \
           3
            \
             4
              \
               5
The stack can contain all five nodes before they
are processed.
Therefore:
Stack space = O(N)
2. OTHER VARIABLES
We use:
prev
current
These are individual variables.
They use constant extra space.
Therefore:
Other space = O(1)
TOTAL SPACE COMPLEXITY:
Stack = O(N)
Other variables = O(1)
Therefore:
SPACE COMPLEXITY = O(N)
IMPORTANT:
The iterative algorithm uses an explicit stack.
The stack is the main additional memory.
11. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: EMPTY TREE
Input:
root = None
Expected:
True
Reason:
An empty tree is considered a valid BST.
There are no invalid values.
EDGE CASE 2: ONE NODE
Input:
root = [5]
Expected:
True
Reason:
A tree with one node is a valid BST.
There are no left or right children.
EDGE CASE 3: VALID BST
Input:
root = [2, 1, 3]
Expected:
True
Reason:
Inorder traversal:
1 -> 2 -> 3
Values are strictly increasing.
EDGE CASE 4: INVALID LEFT CHILD
Input:
root = [5, 6, 7]
Expected:
False
Reason:
The left child is 6.
But:
6 > 5
The left child must be smaller than its parent.
EDGE CASE 5: INVALID RIGHT CHILD
Input:
root = [5, 1, 4]
Expected:
False
Reason:
The right child is 4.
But:
4 < 5
The right child must be greater than its parent.
EDGE CASE 6: DUPLICATE VALUES
Input:
root = [2, 2, 3]
Expected:
False
Reason:
Duplicate values are not allowed.
EDGE CASE 7: INVALID DEEPER NODE
Input:
root = [5, 1, 7, None, None, 3, 8]
Expected:
False
Reason:
The value 3 is inside the right subtree of 5.
But:
3 < 5
It violates the BST rule.
EDGE CASE 8: NEGATIVE VALUES
Input:
root = [0, -3, 5]
Expected:
True
Reason:
-3 < 0 < 5
Negative values are allowed.
EDGE CASE 9: STRICTLY INCREASING RIGHT SIDE
Input:
root = [1, None, 2, None, 3]
Expected:
True
Reason:
Inorder traversal:
1 -> 2 -> 3
Values are strictly increasing.
EDGE CASE 10: VERY LARGE VALUES
Input:
root = [1000000000, -1000000000, 2000000000]
Expected:
True
Reason:
Python integers support large values.
The BST ordering rules are still satisfied.
12. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Input:
root = [2, 1, 3]
Expected:
True
Test 2:
Input:
root = [5, 1, 4, None, None, 3, 6]
Expected:
False
Test 3:
Input:
root = [2, 2, 2]
Expected:
False
Test 4:
Input:
root = None
Expected:
True
Test 5:
Input:
root = [5]
Expected:
True
Test 6:
Input:
root = [5, 6, 7]
Expected:
False
Test 7:
Input:
root = [5, 1, 4]
Expected:
False
Test 8:
Input:
root = [0, -3, 5]
Expected:
True
Test 9:
Input:
root = [1, None, 2, None, 3]
Expected:
True
Test 10:
Input:
root = [1000000000, -1000000000, 2000000000]
Expected:
True
Test 11:
Input:
root = [10, 5, 15, None, None, 6, 20]
Expected:
False
Test 12:
Input:
root = [8, 3, 10, 1, 6, 9, 14]
Expected:
True
========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand the Validate Binary Search Tree problem.
[ ] I understand the three rules of a valid BST.
[ ] I understand why duplicate values are not allowed.
[ ] I understand inorder traversal.
[ ] I understand LEFT -> ROOT -> RIGHT.
[ ] I understand why inorder traversal of a valid BST
    produces strictly increasing values.
[ ] I understand what a stack is.
[ ] I understand LIFO: Last In, First Out.
[ ] I understand why we store tree nodes in the stack.
[ ] I understand what prev stores.
[ ] I understand why prev starts with None.
[ ] I understand what current represents.
[ ] I understand why we use an outer while loop.
[ ] I understand why we use an inner while loop.
[ ] I understand why we move as far left as possible.
[ ] I understand what stack.append() does.
[ ] I understand what stack.pop() returns.
[ ] I understand why we pop a node before processing it.
[ ] I understand why we compare current.val with prev.
[ ] I understand why we use <= instead of <.
[ ] I understand why we update prev.
[ ] I understand why we move to the right child.
[ ] I understand why we return False immediately.
[ ] I understand why we return True after processing
    every node.
[ ] I understand the difference between recursive
    and iterative inorder traversal.
[ ] I understand why this solution is iterative.
[ ] I understand why every node is pushed once.
[ ] I understand why every node is popped once.
[ ] I understand why time complexity is O(N).
[ ] I understand why space complexity is O(N).
[ ] I can dry-run a valid BST.
[ ] I can dry-run an invalid BST.
[ ] I can write this solution without looking.
========================================================
"""
from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        stack = []
        prev = None
        current = root
        while current or stack:
            while current:
                stack.append(current)
                current = current.left
            current = stack.pop()
            if prev is not None and current.val <= prev:
                return False
            prev = current.val
            current = current.right
        return True

# ------------------------------------------------------
# HELPER FUNCTION TO BUILD A BINARY TREE
# ------------------------------------------------------
def buildTree(values):
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    while queue and i < len(values):
        current = queue.pop(0)
        if i < len(values) and values[i] is not None:
            current.left = TreeNode(values[i])
            queue.append(current.left)
        i += 1
        if i < len(values) and values[i] is not None:
            current.right = TreeNode(values[i])
            queue.append(current.right)
        i += 1
    return root

# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------
solution = Solution()
test_cases = [
    ([2, 1, 3], True),
    ([5, 1, 4, None, None, 3, 6], False),
    ([2, 2, 2], False),
    ([], True),
    ([5], True),
    ([5, 6, 7], False),
    ([5, 1, 4], False),
    ([0, -3, 5], True),
    ([1, None, 2, None, 3], True),
    ([1000000000, -1000000000, 2000000000], True),
    ([10, 5, 15, None, None, 6, 20], False),
    ([8, 3, 10, 1, 6, 9, 14], True)
]
passed = 0
print("VALIDATE BINARY SEARCH TREE - TEST RESULTS")
print("----------------------------------------------")
for values, expected in test_cases:
    root = buildTree(values)
    result = solution.isValidBST(root)
    print("Input:", values)
    print("Expected:", expected)
    print("Actual:", result)
    if result == expected:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("----------------------------------------------")
print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")
