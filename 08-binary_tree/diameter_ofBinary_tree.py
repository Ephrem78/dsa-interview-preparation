
"""
========================================================
PROBLEM: DIAMETER OF BINARY TREE
TOPIC: BINARY TREE + RECURSION
APPROACH: DEPTH-FIRST SEARCH (DFS) + RECURSIVE HEIGHT
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given the root of a binary tree:
Return the length of the diameter of the tree.
What is the diameter of a binary tree?
The diameter is the length of the longest path between any two nodes in the tree.
IMPORTANT:
- The path may or may not pass through the root.
- The path does not need to start at the root.
- The path does not need to end at the root.
- The path must follow the connections between tree nodes.
IMPORTANT:
The length of a path is measured by the NUMBER OF EDGES.
It is NOT measured by the number of nodes.
Example:
    1
   / \
  2   3
 / \
4   5
One longest path is:
4 -> 2 -> 1 -> 3
Number of edges = 3
Number of nodes = 4
Therefore:
Diameter = 3
IMPORTANT DIFFERENCE:
HEIGHT:
The number of nodes along the longest path from a node to a leaf.
DIAMETER:
The maximum number of edges between any two nodes in the entire tree.
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
root = [1, 2, 3, 4, 5]
Output:
3
Tree:
      1
     / \
    2   3
   / \
  4   5
Explanation:
One longest path is:
4 -> 2 -> 1 -> 3
Number of edges = 3
Another longest path is:
4 -> 2 -> 1 -> 5
Number of edges = 3
Therefore:
Diameter = 3
Example 2:
Input:
root = [1, 2]
Output:
1
Tree:
  1
 /
2
Explanation:
The longest path is:
1 -> 2
Number of edges = 1
Therefore:
Diameter = 1
Example 3:
Input:
root = [1]
Output:
0
Tree:
1
Explanation:
There is only one node.
There are no edges connecting different nodes.
Therefore:
Diameter = 0
Example 4:
Input:
root = [1, 2, None, 3, 4, 5, 6, 7, 8]
Output:
4
Explanation:
The longest path is:
7 -> 4 -> 2 -> 3 -> 5
Number of edges = 4
IMPORTANT:
This path does not pass through the root.
This demonstrates why we must calculate the diameter at EVERY NODE, not only at the root.
3. MY APPROACH: DFS + RECURSIVE HEIGHT
--------------------------------------------------------
I use two main concepts:
1. DEPTH-FIRST SEARCH (DFS)
2. RECURSION
I also use one important variable:
maxDiameter
MY MAIN IDEA:
At every node, calculate:
1. The height of the left subtree.
2. The height of the right subtree.
3. The diameter passing through the current node.
FORMULA:
DIAMETER THROUGH CURRENT NODE =
LEFT HEIGHT + RIGHT HEIGHT
Then:
Update maxDiameter if the new diameter is larger.
Finally:
Return the height of the current node.
HEIGHT FORMULA:
HEIGHT = 1 + MAX(LEFT HEIGHT, RIGHT HEIGHT)
IMPORTANT:
The height and diameter are different values.
The helper function returns HEIGHT.
The global variable stores DIAMETER.
MY STEPS:
1. Create a variable called maxDiameter and initialize it to zero.
2. Call getHeight(root) to start the recursive DFS.
3. If the current node is None, return zero.
4. Recursively calculate the height of the left subtree.
5. Recursively calculate the height of the right subtree.
6. Calculate the diameter passing through the current node.
7. Update maxDiameter if the new diameter is larger.
8. Return 1 + max(leftHeight, rightHeight).
9. Continue until every node has been processed.
10. Return maxDiameter.
WHY DO WE USE DFS?
DFS means Depth-First Search.
It explores a tree by going as deep as possible before returning to previous nodes.
In this problem:
We visit the left subtree first.
Then we visit the right subtree.
Finally, we process the current node.
This is called POSTORDER TRAVERSAL.
POSTORDER ORDER:
1. LEFT SUBTREE
2. RIGHT SUBTREE
3. CURRENT NODE
WHY POSTORDER?
Because we need the heights of both children before calculating the diameter at the current node.
4. PYTHON SOLUTION
--------------------------------------------------------
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def diameterOfBinaryTree(self, root: TreeNode) -> int:
        # Store the maximum diameter found so far
        self.maxDiameter = 0

        # Calculate the height of the tree using recursion
        self.getHeight(root)

        # Return the maximum diameter
        return self.maxDiameter

    def getHeight(self, node: TreeNode) -> int:
        # Base case: an empty node has height zero
        if node is None:
            return 0

        # Calculate the height of the left subtree
        leftHeight = self.getHeight(node.left)

        # Calculate the height of the right subtree
        rightHeight = self.getHeight(node.right)

        # Calculate the diameter passing through the current node
        currentDiameter = leftHeight + rightHeight

        # Keep the largest diameter found so far
        self.maxDiameter = max(self.maxDiameter, currentDiameter)

        # Return the height of the current node
        return 1 + max(leftHeight, rightHeight)


"""
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
class TreeNode:
Creates a class called TreeNode.
It represents one node inside a binary tree.
Every node contains:
1. val: The value stored inside the node.
2. left: A reference to the left child.
3. right: A reference to the right child.
def __init__(self, val=0, left=None, right=None):
This is the constructor.
It initializes a new tree node.
self.val = val
Stores the node's value.
self.left = left
Stores the reference to the left child.
self.right = right
Stores the reference to the right child.
Example:
root = TreeNode(1)
Creates:
    1
root.left = TreeNode(2)
Creates:
    1
   /
  2
root.right = TreeNode(3)
Creates:
    1
   / \
  2   3
IMPORTANT:
The TreeNode class is included here to make the file runnable.
LeetCode already provides the TreeNode definition.
A. CREATE THE SOLUTION CLASS
--------------------------------------------------------
class Solution:
Creates a class called Solution.
LeetCode commonly uses this class structure.
def diameterOfBinaryTree(self, root: TreeNode) -> int:
Creates the main function.
It receives the root of a binary tree.
self:
Refers to the current object of the Solution class.
root:
The starting node of the binary tree.
TreeNode:
The expected type of the input node.
-> int:
Means the function returns an integer.
Why an integer?
Because the diameter is the number of edges.
B. INITIALIZE THE MAXIMUM DIAMETER
--------------------------------------------------------
self.maxDiameter = 0
Creates an instance variable called maxDiameter.
It stores the largest diameter found so far.
Why initialize it to zero?
Because we have not calculated any diameter yet.
Example:
self.maxDiameter = 0
Later, if we find a diameter of 2:
self.maxDiameter = 2
If we find a diameter of 3:
self.maxDiameter = 3
We always keep the largest diameter.
IMPORTANT:
Why use self.maxDiameter instead of a normal local variable?
Because the recursive getHeight() function needs to update the same maximum diameter while processing different nodes.
self.maxDiameter belongs to the Solution object.
Therefore, all recursive calls can access and update it.
IMPORTANT:
We initialize it inside diameterOfBinaryTree().
This ensures that every new call starts with zero.
C. START THE RECURSIVE DFS
--------------------------------------------------------
self.getHeight(root)
Calls the helper function called getHeight.
We pass the root node.
The function starts calculating the height of the tree.
IMPORTANT:
We do not directly return getHeight(root).
WHY?
Because getHeight() returns HEIGHT.
But the original problem asks for DIAMETER.
The helper function updates self.maxDiameter while calculating heights.
Therefore, we call it first and then return maxDiameter.
D. RETURN THE MAXIMUM DIAMETER
--------------------------------------------------------
return self.maxDiameter
Returns the largest diameter found during the recursive traversal.
Every node is processed.
Every possible diameter passing through a node is considered.
Therefore:
self.maxDiameter = ANSWER
E. CREATE THE RECURSIVE HELPER FUNCTION
--------------------------------------------------------
def getHeight(self, node: TreeNode) -> int:
Creates a helper function called getHeight.
Its responsibility is to calculate the height of a subtree.
IMPORTANT:
This function returns HEIGHT, not DIAMETER.
Why do we need a helper function?
Because the main function needs to calculate the heights of the left and right subtrees.
The helper function performs this calculation recursively.
F. BASE CASE
--------------------------------------------------------
if node is None:
    return 0
THIS IS THE BASE CASE OF RECURSION.
What does node is None mean?
It means we have reached an empty position in the tree.
There is no node to process.
Why return zero?
Because an empty subtree has height zero.
Example:
    1
   /
  2
 /
None
When recursion reaches the missing left child of node 2:
node = None
Therefore:
return 0
IMPORTANT:
The base case stops recursion.
Without a base case, recursive calls would continue indefinitely.
G. CALCULATE THE LEFT SUBTREE HEIGHT
--------------------------------------------------------
leftHeight = self.getHeight(node.left)
Calls getHeight() again.
This time, we pass the left child of the current node.
The function calculates the height of the entire left subtree.
Example:
      1
     /
    2
   /
  4
When the current node is 1:
node.left represents node 2.
Therefore:
leftHeight = self.getHeight(node 2)
The recursive function continues down the left side until it reaches None.
Then it returns the calculated height.
IMPORTANT:
The function does not simply visit one left child.
It recursively explores the entire left subtree.
H. CALCULATE THE RIGHT SUBTREE HEIGHT
--------------------------------------------------------
rightHeight = self.getHeight(node.right)
Calls getHeight() again.
This time, we pass the right child of the current node.
The function calculates the height of the entire right subtree.
Example:
      1
     / \
    2   3
       /
      5
When the current node is 1:
node.right represents node 3.
Therefore:
rightHeight = self.getHeight(node 3)
The function explores the entire right subtree.
IMPORTANT:
We calculate both heights before calculating the diameter.
WHY?
Because we need both values to calculate the longest path passing through the current node.
I. CALCULATE THE CURRENT DIAMETER
--------------------------------------------------------
currentDiameter = leftHeight + rightHeight
THIS IS THE MOST IMPORTANT FORMULA IN THE ALGORITHM.
The diameter passing through the current node is:
LEFT HEIGHT + RIGHT HEIGHT
Why?
Because the longest path passing through the current node can travel:
1. From the deepest node in the left subtree to the current node.
2. From the current node to the deepest node in the right subtree.
Example:
      1
     / \
    2   3
   / \
  4   5
At node 2:
leftHeight = 1
rightHeight = 1
Therefore:
currentDiameter = 1 + 1
currentDiameter = 2
The longest path passing through node 2 is:
4 -> 2 -> 5
Number of edges = 2
IMPORTANT:
Why are we adding heights instead of adding one?
Because the current node is the connection point between both subtrees.
The left height counts the edges from the current node to the deepest left node.
The right height counts the edges from the current node to the deepest right node.
Together, they give the number of edges in the complete path.
IMPORTANT DIFFERENCE:
The heights are measured in NODES.
But when we add the left and right heights, we calculate the number of EDGES in the path.
This works because the current node is counted once in each height.
J. UPDATE THE MAXIMUM DIAMETER
--------------------------------------------------------
self.maxDiameter = max(self.maxDiameter, currentDiameter)
Python's max() function returns the larger of two values.
We compare:
1. The maximum diameter found so far.
2. The diameter passing through the current node.
Example:
self.maxDiameter = 2
currentDiameter = 3
Comparison:
max(2, 3)
Result:
3
Therefore:
self.maxDiameter = 3
Another example:
self.maxDiameter = 3
currentDiameter = 1
Comparison:
max(3, 1)
Result:
3
We never replace the maximum diameter with a smaller value.
WHY DO WE UPDATE AT EVERY NODE?
Because the diameter may not pass through the root.
Example:
          1
         /
        2
       / \
      3   4
     /     \
    5       6
The longest path is:
5 -> 3 -> 2 -> 4 -> 6
Number of edges = 4
This path does not pass through the root.
If we calculated the diameter only at the root, we could miss the actual answer.
Therefore:
We calculate the diameter at EVERY NODE.
K. RETURN THE HEIGHT OF THE CURRENT NODE
--------------------------------------------------------
return 1 + max(leftHeight, rightHeight)
This line returns the height of the current node.
Let's understand the formula.
HEIGHT = 1 + MAX(LEFT HEIGHT, RIGHT HEIGHT)
Why add 1?
Because we must count the current node itself.
Example:
      1
     / \
    2   3
   /
  4
At node 2:
leftHeight = 1
rightHeight = 0
Therefore:
height = 1 + max(1, 0)
height = 2
The height of node 2 is 2 nodes.
The longest path is:
2 -> 4
IMPORTANT:
Why do we use max() instead of adding the two heights?
Because HEIGHT follows only ONE branch.
We want the longest path from the current node down to a leaf.
We cannot travel down both the left and right branches when calculating height.
DIAMETER:
leftHeight + rightHeight
HEIGHT:
1 + max(leftHeight, rightHeight)
These are two different calculations.
L. UNDERSTAND WHY THE ALGORITHM WORKS
--------------------------------------------------------
At every node, we perform two jobs.
JOB 1:
Calculate the diameter passing through the current node.
Formula:
leftHeight + rightHeight
Store the largest result in:
self.maxDiameter
JOB 2:
Return the height to the parent node.
Formula:
1 + max(leftHeight, rightHeight)
WHY DOES THIS WORK?
Every path in a binary tree has a highest node (the node where the path changes direction, or an endpoint for a one-sided path).
The longest path can therefore be considered as a path passing through some node.
When we calculate leftHeight + rightHeight at every node, we consider the longest possible path passing through each node.
The largest of these values is the tree's diameter.
6. UNDERSTANDING RECURSION AND THE CALL STACK
--------------------------------------------------------
Recursion means a function calls itself.
In this problem:
getHeight() calls getHeight() again.
Example:
      1
     / \
    2   3
   / \
  4   5
When we call:
getHeight(1)
The following calls happen:
getHeight(1)
    |
    +---- getHeight(2)
    |         |
    |         +---- getHeight(4)
    |         |
    |         +---- getHeight(5)
    |
    +---- getHeight(3)
IMPORTANT:
The function must wait for its child calls to finish.
Python uses the CALL STACK to remember these unfinished function calls.
Each recursive call has its own:
- node
- leftHeight
- rightHeight
- local variables
When a recursive call finishes:
It returns a value to the function that called it.
This is called RETURNING FROM RECURSION.
POSTORDER EXECUTION:
1. Go to the left child.
2. Go to the right child.
3. Process the current node.
Why is this important?
Because we cannot calculate the height of a parent until we know the heights of its children.
7. COMPLETE DRY RUN
--------------------------------------------------------
Input:
        1
       / \
      2   3
     / \
    4   5
Expected:
3
INITIAL STATE:
self.maxDiameter = 0
We call:
getHeight(1)
IMPORTANT:
We first travel down to the deepest left and right children.
We calculate values while returning from recursion.
ITERATION 1: NODE 4
Current node:
4
Left child:
None
Right child:
None
Call:
getHeight(None)
Returns:
0
Therefore:
leftHeight = 0
rightHeight = 0
Calculate diameter:
currentDiameter = 0 + 0
currentDiameter = 0
Update:
self.maxDiameter = max(0, 0)
self.maxDiameter = 0
Calculate height:
height = 1 + max(0, 0)
height = 1
Return:
1
Node 4 returns height 1 to node 2.
ITERATION 2: NODE 5
Current node:
5
Left child:
None
Right child:
None
Both recursive calls return:
0
Therefore:
leftHeight = 0
rightHeight = 0
Calculate diameter:
currentDiameter = 0 + 0
currentDiameter = 0
Update:
self.maxDiameter = max(0, 0)
self.maxDiameter = 0
Calculate height:
height = 1 + max(0, 0)
height = 1
Return:
1
Node 5 returns height 1 to node 2.
ITERATION 3: NODE 2
Current node:
2
We have received the results from both children.
Left subtree:
Node 4 returned 1.
Therefore:
leftHeight = 1
Right subtree:
Node 5 returned 1.
Therefore:
rightHeight = 1
Calculate diameter:
currentDiameter = 1 + 1
currentDiameter = 2
Update:
self.maxDiameter = max(0, 2)
self.maxDiameter = 2
The path is:
4 -> 2 -> 5
Number of edges = 2
Calculate height:
height = 1 + max(1, 1)
height = 2
Return:
2
Node 2 returns height 2 to node 1.
ITERATION 4: NODE 3
Current node:
3
Left child:
None
Right child:
None
Both recursive calls return:
0
Therefore:
leftHeight = 0
rightHeight = 0
Calculate diameter:
currentDiameter = 0 + 0
currentDiameter = 0
Update:
self.maxDiameter = max(2, 0)
self.maxDiameter = 2
Calculate height:
height = 1 + max(0, 0)
height = 1
Return:
1
Node 3 returns height 1 to node 1.
ITERATION 5: NODE 1 (ROOT)
Current node:
1
We have received the results from both children.
Left subtree:
Node 2 returned 2.
Therefore:
leftHeight = 2
Right subtree:
Node 3 returned 1.
Therefore:
rightHeight = 1
Calculate diameter:
currentDiameter = 2 + 1
currentDiameter = 3
Update:
self.maxDiameter = max(2, 3)
self.maxDiameter = 3
The path is:
4 -> 2 -> 1 -> 3
Number of edges = 3
Calculate height:
height = 1 + max(2, 1)
height = 3
Return:
3
The root returns height 3.
The recursive traversal is now complete.
FINAL RESULT:
self.maxDiameter = 3
Diameter of Binary Tree = 3
IMPORTANT:
The main function does not return the root's height.
It returns self.maxDiameter.
8. WHY DO WE USE DFS + POSTORDER?
--------------------------------------------------------
DFS explores the tree deeply before returning to previous nodes.
Postorder processes:
1. LEFT
2. RIGHT
3. ROOT
Why do we need this order?
Because the current node depends on the heights of its children.
We cannot calculate:
leftHeight + rightHeight
until both child heights are available.
Example:
      1
     / \
    2   3
At node 1:
We need the height of node 2.
We need the height of node 3.
Only then can we calculate the diameter passing through node 1.
Therefore:
POSTORDER TRAVERSAL IS THE NATURAL APPROACH.
9. TIME COMPLEXITY
--------------------------------------------------------
O(N)
Where:
N = Number of nodes in the binary tree.
There are two important operations.
1. RECURSIVE TREE TRAVERSAL
self.getHeight(node.left)
self.getHeight(node.right)
Every node is visited exactly once.
At each node, we perform a constant amount of work:
- Check the base case.
- Calculate the left height.
- Calculate the right height.
- Calculate the current diameter.
- Update the maximum diameter.
- Return the height.
Therefore:
Time complexity = O(N)
2. MAXIMUM DIAMETER UPDATE
self.maxDiameter = max(self.maxDiameter, currentDiameter)
Python's max() compares two numbers.
This takes constant time.
Therefore:
O(1) per node.
TOTAL TIME COMPLEXITY:
N nodes * O(1) work per node.
Therefore:
TIME COMPLEXITY = O(N)
IMPORTANT:
We do not repeatedly traverse the same subtree.
Each node is processed once.
10. SPACE COMPLEXITY
--------------------------------------------------------
O(H)
Where:
H = Height of the binary tree.
The main additional memory comes from the RECURSION CALL STACK.
1. RECURSION CALL STACK
Every recursive call is stored in the call stack until it finishes.
In the worst case, the maximum number of active recursive calls is proportional to the tree height.
CASE 1: BALANCED BINARY TREE
Example:
        1
       / \
      2   3
     / \ / \
    4  5 6  7
The tree height is approximately:
O(log N)
Therefore:
Recursion space = O(log N)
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
Its height is:
O(N)
Therefore:
Recursion space = O(N)
2. OTHER VARIABLES
We use:
self.maxDiameter
leftHeight
rightHeight
currentDiameter
node
These variables use constant space per active recursive call.
The recursive call stack is the dominant additional space.
TOTAL SPACE COMPLEXITY:
O(H)
Worst case:
O(N)
Balanced tree:
O(log N)
IMPORTANT:
Unlike the histogram problem, we do not create an additional stack or list.
Python manages the recursive call stack automatically.
11. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: EMPTY TREE
Input:
root = None
Expected:
0
Reason:
The root is None.
The base case returns zero.
No diameter exists.
EDGE CASE 2: ONE NODE
Input:
root = [1]
Expected:
0
Reason:
There is only one node.
There are no edges.
EDGE CASE 3: TWO NODES
Input:
root = [1, 2]
Expected:
1
Reason:
There is one connection between the nodes.
EDGE CASE 4: THREE NODES
Input:
root = [1, 2, 3]
Expected:
2
Reason:
The longest path is:
2 -> 1 -> 3
Number of edges = 2
EDGE CASE 5: BALANCED BINARY TREE
Input:
root = [1, 2, 3, 4, 5, 6, 7]
Expected:
4
Reason:
One longest path is:
4 -> 2 -> 1 -> 3 -> 6
Number of edges = 4
EDGE CASE 6: LEFT-SKEWED TREE
Input:
root = [1, 2, None, 3, None, 4]
Expected:
3
Reason:
The longest path is:
1 -> 2 -> 3 -> 4
Number of edges = 3
EDGE CASE 7: RIGHT-SKEWED TREE
Input:
root = [1, None, 2, None, 3, None, 4]
Expected:
3
Reason:
The longest path contains four nodes.
Number of edges = 3
EDGE CASE 8: DIAMETER DOES NOT PASS THROUGH ROOT
Input:
root = [1, 2, None, 3, 4, 5, 6, 7, 8]
Expected:
4
Reason:
The longest path is:
7 -> 4 -> 2 -> 3 -> 5
Number of edges = 4
The path is inside the left subtree.
EDGE CASE 9: ROOT WITH ONLY ONE CHILD
Input:
root = [1, 2, None, 3, None, 4]
Expected:
3
Reason:
The longest path is:
1 -> 2 -> 3 -> 4
Number of edges = 3
EDGE CASE 10: DIFFERENT NODE VALUES
Input:
root = [-10, -20, 30, -40, 50]
Expected:
3
Reason:
The diameter depends on the tree structure, not the numerical values.
One longest path is:
-40 -> -20 -> -10 -> 30
Number of edges = 3
12. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Input:
root = [1, 2, 3, 4, 5]
Expected:
3
Test 2:
Input:
root = [1, 2]
Expected:
1
Test 3:
Input:
root = [1]
Expected:
0
Test 4:
Input:
root = None
Expected:
0
Test 5:
Input:
root = [1, 2, 3]
Expected:
2
Test 6:
Input:
root = [1, 2, 3, 4, 5, 6, 7]
Expected:
4
Test 7:
Input:
root = [1, 2, None, 3, None, 4]
Expected:
3
Test 8:
Input:
root = [1, None, 2, None, 3, None, 4]
Expected:
3
Test 9:
Input:
root = [1, 2, None, 3, 4, 5, 6, 7, 8]
Expected:
4
Test 10:
Input:
root = [-10, -20, 30, -40, 50]
Expected:
3
========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand the Diameter of Binary Tree problem.
[ ] I understand the difference between height and diameter.
[ ] I understand that diameter is measured in edges.
[ ] I understand what a binary tree node represents.
[ ] I understand the TreeNode class.
[ ] I understand the constructor __init__().
[ ] I understand self.val, self.left and self.right.
[ ] I understand the Solution class.
[ ] I understand the diameterOfBinaryTree() function.
[ ] I understand why maxDiameter starts at zero.
[ ] I understand why we use self.maxDiameter.
[ ] I understand why we initialize maxDiameter for every new call.
[ ] I understand why we need a helper function.
[ ] I understand what getHeight() does.
[ ] I understand the base case: node is None.
[ ] I understand why an empty subtree has height zero.
[ ] I understand how recursion works.
[ ] I understand how the call stack works.
[ ] I understand why we calculate the left subtree height.
[ ] I understand why we calculate the right subtree height.
[ ] I understand what leftHeight represents.
[ ] I understand what rightHeight represents.
[ ] I understand why we use DFS.
[ ] I understand what postorder traversal means.
[ ] I understand LEFT -> RIGHT -> ROOT.
[ ] I understand why we calculate diameter at every node.
[ ] I understand the formula leftHeight + rightHeight.
[ ] I understand why the diameter is measured in edges.
[ ] I understand why we update maxDiameter with max().
[ ] I understand why the diameter might not pass through the root.
[ ] I understand the formula 1 + max(leftHeight, rightHeight).
[ ] I understand why getHeight() returns height, not diameter.
[ ] I understand why the main function returns maxDiameter.
[ ] I understand the complete recursive dry run.
[ ] I understand why every node is visited once.
[ ] I understand why time complexity is O(N).
[ ] I understand why space complexity is O(H).
[ ] I understand why a skewed tree can require O(N) space.
[ ] I understand the difference between balanced and skewed trees.
[ ] I can write this solution without looking.
========================================================
"""

# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------
from collections import deque


# Build a binary tree from a level-order list
def build_tree(values):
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
    ([1, 2, 3, 4, 5], 3),
    ([1, 2], 1),
    ([1], 0),
    (None, 0),
    ([1, 2, 3], 2),
    ([1, 2, 3, 4, 5, 6, 7], 4),
    ([1, 2, None, 3, None, 4], 3),
    ([1, None, 2, None, 3, None, 4], 3),
    ([1, 2, None, 3, 4, 5, 6, 7, 8], 4),
    ([-10, -20, 30, -40, 50], 3)
]

passed = 0

print("DIAMETER OF BINARY TREE - TEST RESULTS")
print("----------------------------------------------")

for values, expected in test_cases:
    root = build_tree(values)
    result = solution.diameterOfBinaryTree(root)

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
