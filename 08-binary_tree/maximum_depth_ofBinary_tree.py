
"""
========================================================
PROBLEM: MAXIMUM DEPTH OF BINARY TREE
TOPIC: BINARY TREE + RECURSION
APPROACH: DEPTH-FIRST SEARCH (DFS) + RECURSIVE TRAVERSAL
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given the root of a binary tree:
Return its maximum depth.
What is the maximum depth?
The maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.
IMPORTANT:
A leaf node is a node that has:
- No left child.
- No right child.
In simple words:
Find the longest path from the root to any leaf.
Count how many nodes are on that path.
Example:
        3
       / \
      9   20
         /  \
        15   7
The longest paths are:
Path 1:
3 -> 20 -> 15
Depth = 3 nodes
Path 2:
3 -> 20 -> 7
Depth = 3 nodes
Therefore:
Maximum depth = 3
IMPORTANT:
We count NODES, not edges.
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
root = [3, 9, 20, None, None, 15, 7]
Output:
3
Explanation:
The tree looks like:
        3
       / \
      9   20
         /  \
        15   7
The longest path is:
3 -> 20 -> 15
Number of nodes = 3
Therefore:
Maximum depth = 3
Example 2:
Input:
root = [1, None, 2]
Output:
2
Explanation:
The tree looks like:
    1
     \
      2
The longest path is:
1 -> 2
Number of nodes = 2
Therefore:
Maximum depth = 2
Example 3:
Input:
root = []
Output:
0
Explanation:
The tree is empty.
There is no root node.
Therefore:
Maximum depth = 0
Example 4:
Input:
root = [1, 2, 3, 4, 5]
Output:
3
Explanation:
The tree looks like:
        1
       / \
      2   3
     / \
    4   5
The longest paths are:
1 -> 2 -> 4
1 -> 2 -> 5
Each path contains 3 nodes.
Therefore:
Maximum depth = 3
3. MY APPROACH: DEPTH-FIRST SEARCH (DFS) + RECURSION
--------------------------------------------------------
I use one main algorithm:
1. DEPTH-FIRST SEARCH (DFS)
I use recursion to explore the left and right subtrees.
IMPORTANT:
A binary tree node can have:
- A left child.
- A right child.
- Both children.
- No children.
MY STEPS:
1. Receive the root node.
2. Check whether the root is None.
3. If the root is None, return 0.
4. Otherwise:
   a. Recursively calculate the maximum depth of the left subtree.
   b. Recursively calculate the maximum depth of the right subtree.
   c. Compare the two depths.
   d. Select the larger depth.
   e. Add 1 for the current root node.
5. Return the calculated maximum depth.
WHY DO WE USE RECURSION?
Because every subtree is itself a binary tree.
We can solve the same problem on a smaller tree.
For example:
        3
       / \
      9   20
         /  \
        15   7
To calculate the maximum depth of the tree rooted at 3:
1. Calculate the maximum depth of the subtree rooted at 9.
2. Calculate the maximum depth of the subtree rooted at 20.
3. Compare the two results.
4. Add 1 for node 3.
This is the same problem repeated on smaller subtrees.
4. PYTHON SOLUTION
--------------------------------------------------------
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # Check whether the current node does not exist
        if root is None:
            # An empty tree has depth zero
            return 0
        # Calculate the maximum depth of the left subtree
        leftMax = self.maxDepth(root.left)
        # Calculate the maximum depth of the right subtree
        rightMax = self.maxDepth(root.right)
        # Return the larger subtree depth plus the current node
        return max(leftMax, rightMax) + 1
IMPORTANT:
Optional and TreeNode are Python type hints.
For LeetCode, you can use:
from typing import Optional
LeetCode already provides the TreeNode definition.
For our standalone test runner, we will define TreeNode ourselves.
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
class Solution:
Creates a class called Solution.
LeetCode commonly uses this class structure.
def maxDepth(self, root: Optional[TreeNode]) -> int:
Creates a function called maxDepth.
self:
Refers to the current object of the Solution class.
root:
Represents the current node of the binary tree.
Optional[TreeNode]:
Means root can contain:
1. A TreeNode object.
2. None.
Why do we use Optional?
Because an empty tree or missing child is represented by None.
-> int:
Means the function returns an integer.
The returned integer represents the maximum depth.
A. CHECK WHETHER THE CURRENT NODE IS EMPTY
--------------------------------------------------------
if root is None:
Checks whether the current node does not exist.
What does None mean?
None represents the absence of a value or object.
In a binary tree:
- An existing node is a TreeNode object.
- A missing child is None.
Example:
        3
       / \
      9   20
         /  \
        15   7
Node 9 has:
root.left = None
root.right = None
If recursion reaches a missing child:
root = None
The condition becomes:
if root is None:
True
WHY IS THIS IMPORTANT?
Because recursion needs a stopping condition.
Without a stopping condition, the function would continue trying to explore children that do not exist.
This stopping condition is called the BASE CASE.
B. RETURN ZERO FOR AN EMPTY TREE
--------------------------------------------------------
return 0
If the current node is None:
Return 0.
Why zero?
Because an empty tree contains zero nodes.
Example:
    9
Node 9 has no children.
Its left child is None.
Its right child is None.
Therefore:
maxDepth(None) = 0
We use this result when calculating the depth of a leaf node.
IMPORTANT:
This is the BASE CASE of our recursive algorithm.
The base case stops recursion when there are no more nodes to explore.
C. CALCULATE THE LEFT SUBTREE DEPTH
--------------------------------------------------------
leftMax = self.maxDepth(root.left)
This line recursively calculates the maximum depth of the left subtree.
Let's understand each part.
PART 1:
root.left
Accesses the left child of the current node.
Example:
        3
       / \
      9   20
If:
root.val = 3
Then:
root.left.val = 9
PART 2:
self.maxDepth()
Calls the same function again.
Why self?
Because maxDepth is a method inside the Solution class.
self.maxDepth() calls that method using the current Solution object.
PART 3:
self.maxDepth(root.left)
Passes the left child as the new root.
IMPORTANT:
The function does not restart the entire original tree.
It starts working on the left subtree.
Example:
        3
       / \
      9   20
When executing:
leftMax = self.maxDepth(root.left)
The function receives node 9.
The new root is:
root = 9
Now it calculates the maximum depth of the subtree rooted at 9.
PART 4:
leftMax =
Stores the returned result.
Example:
If the left subtree has maximum depth 1:
leftMax = 1
WHY DO WE NEED THIS?
Because we need to compare the maximum depth of the left subtree with the maximum depth of the right subtree.
D. CALCULATE THE RIGHT SUBTREE DEPTH
--------------------------------------------------------
rightMax = self.maxDepth(root.right)
This line recursively calculates the maximum depth of the right subtree.
It works exactly like the left subtree calculation.
PART 1:
root.right
Accesses the right child of the current node.
Example:
        3
       / \
      9   20
If:
root.val = 3
Then:
root.right.val = 20
PART 2:
self.maxDepth(root.right)
Calls the same function again.
This time, the function receives node 20.
The new root is:
root = 20
The function now calculates the maximum depth of the subtree rooted at 20.
PART 3:
rightMax =
Stores the returned result.
Example:
The subtree rooted at 20 looks like:
       20
      /  \
     15   7
Its maximum depth is:
2
Therefore:
rightMax = 2
WHY DO WE NEED THIS?
Because the longest path might exist in the right subtree instead of the left subtree.
E. COMPARE THE LEFT AND RIGHT DEPTHS AND ADD ONE
--------------------------------------------------------
return max(leftMax, rightMax) + 1
THIS IS THE MOST IMPORTANT LINE IN THE ALGORITHM.
It performs two operations.
PART 1:
max(leftMax, rightMax)
Python's max() function returns the larger of two values.
Example 1:
leftMax = 1
rightMax = 2
max(1, 2) = 2
Example 2:
leftMax = 3
rightMax = 1
max(3, 1) = 3
Why do we select the larger value?
Because we need the longest path from the current node to the farthest leaf.
The longest path must continue through either:
- The left subtree.
- The right subtree.
We choose whichever subtree has the greater depth.
PART 2:
+ 1
Adds one for the current node.
Why?
Because leftMax and rightMax count the nodes below the current node.
They do not include the current node itself.
Example:
        3
       / \
      9   20
         /  \
        15   7
Suppose:
leftMax = 1
rightMax = 2
Then:
max(1, 2) = 2
Add 1 for node 3:
2 + 1 = 3
Therefore:
Maximum depth = 3
IMPORTANT:
Every recursive call calculates the depth of its own subtree.
The +1 always counts the current node.
F. UNDERSTANDING THE COMPLETE RECURSIVE FORMULA
--------------------------------------------------------
The mathematical formula is:
maxDepth(root) =
    0                                      if root is None
    1 + max(maxDepth(root.left),
            maxDepth(root.right))         otherwise
In simple words:
1. If there is no node, return zero.
2. Otherwise, calculate the left subtree depth.
3. Calculate the right subtree depth.
4. Select the larger depth.
5. Add one for the current node.
This is the complete logic of the algorithm.
6. JAVA TO PYTHON CONVERSION
--------------------------------------------------------
ORIGINAL JAVA CODE:
class Solution {
    public int maxDepth(TreeNode root) {
        if(root == null){
            return 0;
        }
        else{
            int leftmax = maxDepth(root.left);
            int rightmax = maxDepth(root.right);
            return java.lang.Math.max(leftmax, rightmax) + 1;
        }
    }
}
PYTHON CONVERSION:
class Solution:
    def maxDepth(self, root):
        if root is None:
            return 0
        else:
            leftMax = self.maxDepth(root.left)
            rightMax = self.maxDepth(root.right)
            return max(leftMax, rightMax) + 1
UNDERSTANDING THE CONVERSIONS:
1. JAVA:
public int maxDepth(TreeNode root)
PYTHON:
def maxDepth(self, root):
Explanation:
Python methods use self to refer to the current object.
Python does not use public to declare a method public.
2. JAVA:
root == null
PYTHON:
root is None
Explanation:
Java uses null to represent the absence of an object.
Python uses None.
3. JAVA:
int leftmax
PYTHON:
leftMax
Explanation:
Java explicitly declares the variable type.
Python determines the variable type dynamically.
4. JAVA:
maxDepth(root.left)
PYTHON:
self.maxDepth(root.left)
Explanation:
In Java, the method can call itself directly.
In Python, we use self.maxDepth() because it is an instance method.
5. JAVA:
java.lang.Math.max(leftmax, rightmax)
PYTHON:
max(leftMax, rightMax)
Explanation:
Java uses Math.max().
Python provides the built-in max() function.
6. JAVA:
{}
PYTHON:
Indentation
Explanation:
Java uses curly braces to define code blocks.
Python uses indentation.
IMPORTANT:
The algorithm has not changed.
We only changed the programming language syntax.
7. COMPLETE DRY RUN
--------------------------------------------------------
Input:
root = [3, 9, 20, None, None, 15, 7]
TREE:
        3
       / \
      9   20
         /  \
        15   7
INITIAL FUNCTION CALL:
maxDepth(3)
We start with node 3.
The function executes:
leftMax = self.maxDepth(root.left)
rightMax = self.maxDepth(root.right)
IMPORTANT:
Recursion goes deeper before returning results.
Let's follow the execution.
ITERATION 1: NODE 3
--------------------------------------------------------
Current node:
3
Left child:
9
Right child:
20
The function calls:
maxDepth(9)
Then it calls:
maxDepth(20)
However, the left recursive call must finish before the right recursive call can execute.
Therefore, let's follow the left side first.
ITERATION 2: NODE 9
--------------------------------------------------------
Current node:
9
Left child:
None
Right child:
None
The function calls:
maxDepth(None)
This is the BASE CASE.
LEFT CHILD OF NODE 9:
root = None
Condition:
root is None
Result:
True
Return:
0
RIGHT CHILD OF NODE 9:
root = None
Condition:
root is None
Result:
True
Return:
0
Now node 9 has:
leftMax = 0
rightMax = 0
Calculate:
max(0, 0) + 1
= 0 + 1
= 1
Return:
1
IMPORTANT:
Node 9 has a depth of 1 because it is one node.
RETURN TO NODE 3:
--------------------------------------------------------
The recursive call for the left subtree has finished.
Therefore:
leftMax = 1
Now we execute the right recursive call.
ITERATION 3: NODE 20
--------------------------------------------------------
Current node:
20
Left child:
15
Right child:
7
The function calls:
maxDepth(15)
Then:
maxDepth(7)
Again, the left recursive call finishes first.
ITERATION 4: NODE 15
--------------------------------------------------------
Current node:
15
Left child:
None
Right child:
None
LEFT CHILD:
maxDepth(None) returns 0.
RIGHT CHILD:
maxDepth(None) returns 0.
Therefore:
leftMax = 0
rightMax = 0
Calculate:
max(0, 0) + 1
= 1
Return:
1
Node 15 has depth 1.
ITERATION 5: NODE 7
--------------------------------------------------------
Current node:
7
Left child:
None
Right child:
None
LEFT CHILD:
maxDepth(None) returns 0.
RIGHT CHILD:
maxDepth(None) returns 0.
Therefore:
leftMax = 0
rightMax = 0
Calculate:
max(0, 0) + 1
= 1
Return:
1
Node 7 has depth 1.
RETURN TO NODE 20:
--------------------------------------------------------
Now both recursive calls have finished.
We have:
leftMax = 1
rightMax = 1
Calculate:
max(1, 1) + 1
= 1 + 1
= 2
Return:
2
IMPORTANT:
Node 20 has depth 2.
Because its longest path contains:
20 -> 15
or:
20 -> 7
Each path contains two nodes.
RETURN TO NODE 3:
--------------------------------------------------------
Now both recursive calls have finished.
LEFT SUBTREE:
leftMax = 1
RIGHT SUBTREE:
rightMax = 2
Calculate:
max(1, 2) + 1
= 2 + 1
= 3
Return:
3
FINAL RESULT:
Maximum depth = 3
IMPORTANT RECURSION OBSERVATION:
The function does not calculate the answer from the root down immediately.
Instead:
1. It travels down to the leaf nodes.
2. The base case returns zero.
3. The recursive calls start returning results.
4. Each parent calculates its depth using its children's results.
This process is called returning or unwinding the recursive calls.
8. UNDERSTANDING THE RECURSION TREE
--------------------------------------------------------
A recursion tree shows how the function calls itself.
Original tree:
        3
       / \
      9   20
         /  \
        15   7
Function call structure:
maxDepth(3)
    |
    |--- maxDepth(9)
    |       |
    |       |--- maxDepth(None) = 0
    |       |
    |       |--- maxDepth(None) = 0
    |       |
    |       |--- Returns 1
    |
    |--- maxDepth(20)
            |
            |--- maxDepth(15)
            |       |
            |       |--- maxDepth(None) = 0
            |       |
            |       |--- maxDepth(None) = 0
            |       |
            |       |--- Returns 1
            |
            |--- maxDepth(7)
            |       |
            |       |--- maxDepth(None) = 0
            |       |
            |       |--- maxDepth(None) = 0
            |       |
            |       |--- Returns 1
            |
            |--- Returns 2
Finally:
maxDepth(3) returns 3.
IMPORTANT:
Every function call has its own:
- root
- leftMax
- rightMax
- execution state
These values belong to that particular function call.
When a recursive call returns, the previous function call continues from where it stopped.
This is how Python manages recursive execution.
9. WHY THIS IS DEPTH-FIRST SEARCH (DFS)
--------------------------------------------------------
DFS means Depth-First Search.
It explores a path deeply before moving to another path.
In this problem:
1. We start at the root.
2. We explore the left subtree.
3. We continue exploring its children until we reach missing nodes.
4. We return from those calls.
5. We explore the right subtree.
6. We calculate the maximum depth.
IMPORTANT:
This solution uses recursive DFS.
There are other ways to solve the same problem, such as:
- Iterative DFS using a stack.
- Breadth-First Search (BFS) using a queue.
However, our current approach uses recursion.
WHY IS DFS SUITABLE?
Because we need to calculate information from the child subtrees before calculating the result for their parent.
This is a natural recursive tree problem.
10. TIME COMPLEXITY
--------------------------------------------------------
O(N)
Where:
N = Number of nodes in the binary tree.
WHY O(N)?
Every node must be visited to calculate the maximum depth.
For each node:
1. We check whether it is None.
2. We recursively calculate its left subtree depth.
3. We recursively calculate its right subtree depth.
4. We calculate the maximum of two values.
5. We add one.
The work performed at each actual node is constant.
Every actual node is visited exactly once.
Therefore:
TIME COMPLEXITY = O(N)
IMPORTANT:
We also call the function for missing children.
There are N actual nodes and N + 1 missing-child positions in a non-empty binary tree.
These extra calls still give O(N) total time.
Example:
If the tree has:
N = 5 nodes
The algorithm processes all five nodes and their missing-child positions.
As N grows, the total work grows proportionally to N.
Therefore:
O(N)
11. SPACE COMPLEXITY
--------------------------------------------------------
O(H)
Where:
H = Height of the binary tree.
WHY O(H)?
Because we use recursion.
Every recursive call needs space in Python's call stack.
The call stack stores information about function calls that have not finished.
Example:
        1
       /
      2
     /
    3
The recursive calls follow:
maxDepth(1)
    maxDepth(2)
        maxDepth(3)
            maxDepth(None)
At the deepest point, several calls are waiting to receive their results.
The maximum number of simultaneously active recursive calls depends on the tree height.
Therefore:
RECURSION STACK SPACE = O(H)
TWO IMPORTANT CASES:
CASE 1: BALANCED BINARY TREE
Example:
        1
       / \
      2   3
     / \ / \
    4  5 6  7
The height is approximately:
log2(N)
Therefore:
SPACE COMPLEXITY = O(log N)
CASE 2: SKEWED BINARY TREE
Example:
    1
     \
      2
       \
        3
         \
          4
The tree behaves like a linked list.
Its height can be N.
Therefore:
SPACE COMPLEXITY = O(N)
FINAL SPACE COMPLEXITY:
O(H)
Worst case:
O(N)
Balanced tree:
O(log N)
IMPORTANT:
The recursive solution does not create another list or array.
Its additional memory comes mainly from the recursion call stack.
12. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: EMPTY TREE
Input:
root = []
Expected:
0
Reason:
There is no root node.
The base case immediately returns zero.
EDGE CASE 2: ONE NODE
Input:
root = [5]
Expected:
1
Reason:
The root is also a leaf.
Depth = 1
EDGE CASE 3: TWO NODES
Input:
root = [1, 2]
Expected:
2
Reason:
The longest path is:
1 -> 2
Depth = 2
EDGE CASE 4: LEFT-SKEWED TREE
Input:
root = [1, 2, None, 3]
Expected:
3
Reason:
The tree looks like:
    1
   /
  2
 /
3
Longest path:
1 -> 2 -> 3
Depth = 3
EDGE CASE 5: RIGHT-SKEWED TREE
Input:
root = [1, None, 2, None, 3]
Expected:
3
Reason:
The tree looks like:
1
 \
  2
   \
    3
Longest path:
1 -> 2 -> 3
Depth = 3
EDGE CASE 6: BALANCED TREE
Input:
root = [1, 2, 3, 4, 5, 6, 7]
Expected:
3
Reason:
Every root-to-leaf path contains three nodes.
EDGE CASE 7: LEFT SUBTREE IS DEEPER
Input:
root = [1, 2, 3, 4, None, None, None]
Expected:
3
Reason:
The left subtree has depth 2.
The right subtree has depth 1.
Maximum depth:
max(2, 1) + 1 = 3
EDGE CASE 8: RIGHT SUBTREE IS DEEPER
Input:
root = [1, 2, 3, None, None, 4, 5]
Expected:
3
Reason:
The right subtree has depth 2.
The left subtree has depth 1.
Maximum depth:
max(1, 2) + 1 = 3
EDGE CASE 9: ROOT WITH TWO LEAF CHILDREN
Input:
root = [10, 20, 30]
Expected:
2
Reason:
Both paths contain two nodes.
10 -> 20
10 -> 30
Maximum depth = 2
EDGE CASE 10: LONG SKEWED TREE
Input:
root = [1, 2, None, 3, None, 4]
Expected:
4
Reason:
The longest path contains four nodes.
13. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Input:
root = [3, 9, 20, None, None, 15, 7]
Expected:
3
Test 2:
Input:
root = [1, None, 2]
Expected:
2
Test 3:
Input:
root = []
Expected:
0
Test 4:
Input:
root = [1]
Expected:
1
Test 5:
Input:
root = [1, 2]
Expected:
2
Test 6:
Input:
root = [1, 2, None, 3]
Expected:
3
Test 7:
Input:
root = [1, None, 2, None, 3]
Expected:
3
Test 8:
Input:
root = [1, 2, 3, 4, 5, 6, 7]
Expected:
3
Test 9:
Input:
root = [1, 2, 3, 4, None, None, None]
Expected:
3
Test 10:
Input:
root = [1, 2, 3, None, None, 4, 5]
Expected:
3
Test 11:
Input:
root = [10, 20, 30]
Expected:
2
Test 12:
Input:
root = [1, 2, None, 3, None, 4]
Expected:
4
========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand the Maximum Depth problem.
[ ] I understand what a binary tree is.
[ ] I understand what a root node is.
[ ] I understand what a leaf node is.
[ ] I understand the difference between nodes and edges.
[ ] I understand what None represents in Python.
[ ] I understand what Optional[TreeNode] means.
[ ] I understand what recursion means.
[ ] I understand what a recursive function call does.
[ ] I understand why a function can call itself.
[ ] I understand what a base case is.
[ ] I understand why root is None returns zero.
[ ] I understand why we calculate the left subtree depth.
[ ] I understand why we calculate the right subtree depth.
[ ] I understand what root.left accesses.
[ ] I understand what root.right accesses.
[ ] I understand why we use self.maxDepth().
[ ] I understand what leftMax stores.
[ ] I understand what rightMax stores.
[ ] I understand how Python's max() works.
[ ] I understand why we add 1 to the larger depth.
[ ] I understand the recursive mathematical formula.
[ ] I understand how Java recursion translates into Python.
[ ] I understand how the recursive calls execute.
[ ] I understand how recursive calls return their results.
[ ] I understand how recursion unwinds.
[ ] I understand the recursion tree.
[ ] I understand why this algorithm is DFS.
[ ] I understand why every node is visited once.
[ ] I understand why time complexity is O(N).
[ ] I understand why recursive space complexity is O(H).
[ ] I understand why a balanced tree uses O(log N) stack space.
[ ] I understand why a skewed tree can use O(N) stack space.
[ ] I can write this solution without looking.
========================================================
14. COMPLETE PYTHON TEST RUNNER
--------------------------------------------------------
IMPORTANT:
LeetCode provides TreeNode automatically.
For standalone testing in VS Code, we need to create our own TreeNode class.
We also need a helper function to convert a level-order list into a binary tree.
The helper function is only for testing.
It is not part of the Maximum Depth algorithm.
"""
from typing import Optional
from collections import deque
# ------------------------------------------------------
# BINARY TREE NODE
# ------------------------------------------------------
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
# ------------------------------------------------------
# CONVERT LEVEL-ORDER LIST INTO A BINARY TREE
# ------------------------------------------------------
def buildTree(values):
    # Return None if the input list is empty
    if not values or values[0] is None:
        return None
    # Create the root node
    root = TreeNode(values[0])
    # Create a queue to process nodes level by level
    queue = deque([root])
    # Keep track of the next value in the input list
    i = 1
    # Continue while there are nodes waiting to be processed
    while queue and i < len(values):
        # Remove the next parent node from the queue
        current = queue.popleft()
        # Process the left child
        if i < len(values):
            if values[i] is not None:
                current.left = TreeNode(values[i])
                queue.append(current.left)
            i += 1
        # Process the right child
        if i < len(values):
            if values[i] is not None:
                current.right = TreeNode(values[i])
                queue.append(current.right)
            i += 1
    # Return the completed binary tree
    return root
# ------------------------------------------------------
# MAXIMUM DEPTH SOLUTION
# ------------------------------------------------------
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # Check whether the current node does not exist
        if root is None:
            # An empty tree has depth zero
            return 0
        # Calculate the maximum depth of the left subtree
        leftMax = self.maxDepth(root.left)
        # Calculate the maximum depth of the right subtree
        rightMax = self.maxDepth(root.right)
        # Return the larger subtree depth plus the current node
        return max(leftMax, rightMax) + 1
# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------
solution = Solution()
test_cases = [
    ([3, 9, 20, None, None, 15, 7], 3),
    ([1, None, 2], 2),
    ([], 0),
    ([1], 1),
    ([1, 2], 2),
    ([1, 2, None, 3], 3),
    ([1, None, 2, None, 3], 3),
    ([1, 2, 3, 4, 5, 6, 7], 3),
    ([1, 2, 3, 4, None, None, None], 3),
    ([1, 2, 3, None, None, 4, 5], 3),
    ([10, 20, 30], 2),
    ([1, 2, None, 3, None, 4], 4)
]
passed = 0
print("MAXIMUM DEPTH OF BINARY TREE - TEST RESULTS")
print("--------------------------------------------")
for values, expected in test_cases:
    root = buildTree(values)
    result = solution.maxDepth(root)
    print("Input:", values)
    print("Expected:", expected)
    print("Actual:", result)
    if result == expected:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("--------------------------------------------")
print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")
