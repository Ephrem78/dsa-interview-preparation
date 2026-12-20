
"""
========================================================
PROBLEM: BINARY TREE LEVEL ORDER TRAVERSAL
TOPIC: BINARY TREE
APPROACH: DEPTH-FIRST SEARCH (DFS) + RECURSION
TECHNIQUE: LEVEL TRACKING
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given the root of a binary tree:
Return the level order traversal of its nodes' values.
In simple words:
Visit the tree level by level.
At each level, collect the node values from left to right.
IMPORTANT:
Level 0 contains the root node.
Level 1 contains the root's children.
Level 2 contains the next level of children.
The process continues until every node is visited.
EXAMPLE:
          3
         / \
        9   20
           /  \
          15   7
Level 0:
[3]
Level 1:
[9, 20]
Level 2:
[15, 7]
Final result:
[[3], [9, 20], [15, 7]]
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
root = [3, 9, 20, None, None, 15, 7]
Output:
[[3], [9, 20], [15, 7]]
Explanation:
The root node is 3.
It belongs to level 0.
The left child is 9.
The right child is 20.
Both belong to level 1.
Node 20 has two children:
15 and 7.
Both belong to level 2.
Therefore:
Level 0 = [3]
Level 1 = [9, 20]
Level 2 = [15, 7]
Final result:
[[3], [9, 20], [15, 7]]
Example 2:
Input:
root = []
Output:
[]
Explanation:
The tree is empty.
There are no nodes to visit.
Therefore, return an empty list.
Example 3:
Input:
root = [1]
Output:
[[1]]
Explanation:
The tree contains only one node.
The root belongs to level 0.
Therefore, return [[1]].
3. MY APPROACH: RECURSIVE DFS + LEVEL TRACKING
--------------------------------------------------------
I use two main concepts:
1. DEPTH-FIRST SEARCH (DFS)
2. LEVEL TRACKING
MY DATA STRUCTURE:
result = []
This is a nested list.
It stores the values of the nodes at each level.
Example:
result = [
    [3],
    [9, 20],
    [15, 7]
]
IMPORTANT:
Each inner list represents one level of the binary tree.
MY RECURSIVE FUNCTION:
order(node, level)
It receives two arguments:
1. node:
   The current tree node being visited.
2. level:
   The current depth or level of that node.
The function visits the current node.
Then it recursively visits:
1. The left child.
2. The right child.
IMPORTANT:
We visit the left child before the right child.
This preserves the left-to-right order inside each level.
MY STEPS:
1. Create an empty result list.
2. Check whether the root is None.
3. If the root is None, return the empty result.
4. Start recursive traversal from the root.
5. Give the root level 0.
6. Inside the recursive function:
   a. Check whether result contains the current level.
   b. If the level does not exist, create a new inner list.
   c. Add the current node's value to that level.
   d. If the left child exists, recursively visit it.
   e. Increase the level by 1 when visiting the child.
   f. If the right child exists, recursively visit it.
   g. Increase the level by 1 when visiting the child.
7. Continue until every node is visited.
8. Return result.
WHY DO WE USE LEVEL TRACKING?
Because DFS normally visits nodes by following one branch deeply.
But the problem requires grouping nodes by their levels.
The level variable tells us which inner list should receive each node.
Example:
Node 3 has level 0.
Node 9 has level 1.
Node 20 has level 1.
Node 15 has level 2.
Node 7 has level 2.
Therefore:
result = [[3], [9, 20], [15, 7]]
4. PYTHON SOLUTION
--------------------------------------------------------
"""
class Solution:
    def levelOrder(self, root):
        # Create a list to store the nodes at each level
        result = []
        # Define a recursive function to visit each node
        def order(node, level):
            # Create a new level if it does not exist
            if len(result) == level:
                result.append([])
            # Add the current node value to its level
            result[level].append(node.val)
            # Visit the left child if it exists
            if node.left is not None:
                order(node.left, level + 1)
            # Visit the right child if it exists
            if node.right is not None:
                order(node.right, level + 1)
        # Handle an empty binary tree
        if root is None:
            return result
        # Start traversal from the root at level zero
        order(root, 0)
        # Return the level order traversal
        return result
"""
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
class Solution:
Creates a class called Solution.
LeetCode commonly uses this class structure.
def levelOrder(self, root):
Creates a function called levelOrder.
This is the main function called by LeetCode.
self:
Refers to the current object of the Solution class.
root:
Represents the root node of the binary tree.
The function returns a nested list.
Example:
[[3], [9, 20], [15, 7]]
A. CREATE THE RESULT LIST
--------------------------------------------------------
result = []
Creates an empty Python list.
This list stores the final level order traversal.
IMPORTANT:
We are going to store other lists inside this list.
Therefore, result is a nested list.
Example:
result = []
After processing the root:
result = [[3]]
After processing level 1:
result = [[3], [9, 20]]
After processing level 2:
result = [[3], [9, 20], [15, 7]]
B. DEFINE THE RECURSIVE FUNCTION
--------------------------------------------------------
def order(node, level):
Creates a helper function called order.
This function performs the actual tree traversal.
It receives two arguments.
ARGUMENT 1: node
Represents the current node being visited.
Example:
node.val = 3
Means that the current node contains value 3.
ARGUMENT 2: level
Represents the current node's level in the tree.
Example:
Root:
level = 0
Root's children:
level = 1
Next level:
level = 2
IMPORTANT:
Every time we move from a parent to a child:
level increases by 1.
C. CHECK WHETHER THE LEVEL EXISTS
--------------------------------------------------------
if len(result) == level:
Checks whether the result list already contains
the inner list for the current level.
Let's understand len().
len() returns the number of elements in a list.
Example:
result = [[3]]
len(result) = 1
This means:
We currently have one level stored.
The existing level index is:
0
Now suppose:
level = 1
Comparison:
len(result) == level
1 == 1
TRUE.
We do not have an inner list for level 1 yet.
Therefore, we need to create one.
WHY DO WE USE ==?
Because list indices start from zero.
Example:
result = [[3]]
len(result) = 1
The only available index is:
0
The next level must use index:
1
Therefore, when len(result) == level,
we know that the required level does not exist.
D. CREATE A NEW INNER LIST
--------------------------------------------------------
result.append([])
Adds an empty list to the result list.
Example:
Before:
result = [[3]]
After:
result.append([])
result = [[3], []]
Now:
result[0] represents level 0.
result[1] represents level 1.
IMPORTANT:
We create a new inner list only when we encounter
a level for the first time.
If another node belongs to the same level,
we reuse the existing inner list.
E. ADD THE CURRENT NODE VALUE
--------------------------------------------------------
result[level].append(node.val)
THIS IS ONE OF THE MOST IMPORTANT LINES.
It adds the current node's value to the correct level.
Let's divide this line into three parts.
PART 1:
result[level]
Accesses the inner list belonging to the current level.
Example:
result = [[3], []]
level = 1
result[level] = result[1]
Result:
[]
PART 2:
node.val
Gets the value stored inside the current tree node.
Example:
node.val = 9
PART 3:
.append(node.val)
Adds the node value to the selected inner list.
Example:
result = [[3], []]
level = 1
node.val = 9
After:
result[level].append(node.val)
result = [[3], [9]]
Another node with level 1:
node.val = 20
After:
result = [[3], [9, 20]]
IMPORTANT:
We do not create a new list for every node.
We create one list for each level.
Every node at that level is appended to the same list.
F. CHECK WHETHER THE LEFT CHILD EXISTS
--------------------------------------------------------
if node.left is not None:
Checks whether the current node has a left child.
Let's understand:
node.left
Returns the left child of the current node.
If there is no left child:
node.left is None
If there is a left child:
node.left is not None
Example:
       3
      /
     9
For node 3:
node.left contains node 9.
Therefore:
node.left is not None
Result:
TRUE.
WHY DO WE CHECK THIS?
Because we should not recursively visit a child
that does not exist.
G. RECURSIVELY VISIT THE LEFT CHILD
--------------------------------------------------------
order(node.left, level + 1)
Calls the same recursive function again.
This time:
node.left becomes the new current node.
level + 1 becomes the new level.
Example:
Current node:
3
Current level:
0
Left child:
9
Recursive call:
order(node.left, level + 1)
Becomes:
order(node 9, 1)
The recursive function now processes node 9.
IMPORTANT:
We increase the level by 1 because the child
is exactly one level below its parent.
WHY DO WE USE THE SAME FUNCTION?
This is called recursion.
A recursive function calls itself to solve
a smaller part of the same problem.
In this case:
The function visits a node.
Then it calls itself to visit its children.
The process continues until there are no more children.
H. CHECK WHETHER THE RIGHT CHILD EXISTS
--------------------------------------------------------
if node.right is not None:
Checks whether the current node has a right child.
Example:
       3
        \
         20
For node 3:
node.right contains node 20.
Therefore:
node.right is not None
Result:
TRUE.
If the right child does not exist:
node.right is None
The recursive call will be skipped.
I. RECURSIVELY VISIT THE RIGHT CHILD
--------------------------------------------------------
order(node.right, level + 1)
Calls the same recursive function.
This time:
node.right becomes the current node.
level + 1 becomes its level.
Example:
Current node:
3
Current level:
0
Right child:
20
Recursive call:
order(node.right, level + 1)
Becomes:
order(node 20, 1)
The function now processes node 20.
IMPORTANT:
We visit the left child before the right child.
This is important because the problem requires
the values at each level from left to right.
J. HANDLE AN EMPTY BINARY TREE
--------------------------------------------------------
if root is None:
Checks whether the binary tree is empty.
Example:
root = None
There is no root node.
Therefore, there are no other nodes to visit.
return result
Returns the empty list.
Output:
[]
WHY DO WE CHECK THIS BEFORE RECURSION?
Because the recursive function accesses:
node.val
If root is None, accessing root.val would cause an error.
Therefore, we handle the empty tree first.
K. START THE RECURSIVE TRAVERSAL
--------------------------------------------------------
order(root, 0)
Starts the recursive process.
We pass two arguments.
ARGUMENT 1:
root
The first node of the binary tree.
ARGUMENT 2:
0
The root belongs to level zero.
Example:
          3
         / \
        9   20
The first call is:
order(root, 0)
The current node is 3.
The current level is 0.
The recursive function starts processing the tree.
L. RETURN THE FINAL RESULT
--------------------------------------------------------
return result
Returns the nested list containing all node values.
Example:
result = [
    [3],
    [9, 20],
    [15, 7]
]
This is the required output.
IMPORTANT:
Every node is visited exactly once.
Every node is placed inside the correct level.
The left child is processed before the right child.
6. COMPLETE DRY RUN
--------------------------------------------------------
INPUT:
root = [3, 9, 20, None, None, 15, 7]
TREE:
          3
         / \
        9   20
           /  \
          15   7
INITIAL STATE:
result = []
We start:
order(root, 0)
RECURSION CALL 1:
CURRENT NODE:
3
CURRENT LEVEL:
0
STEP 1:
Check:
len(result) == level
0 == 0
TRUE.
STEP 2:
Create a new inner list.
result.append([])
result = [[]]
STEP 3:
Add the current node value.
result[0].append(3)
result = [[3]]
STEP 4:
Check the left child.
node.left is not None
TRUE.
STEP 5:
Visit the left child.
order(node.left, 1)
The next current node is 9.
RECURSION CALL 2:
CURRENT NODE:
9
CURRENT LEVEL:
1
STEP 1:
Check:
len(result) == level
1 == 1
TRUE.
STEP 2:
Create a new inner list.
result.append([])
result = [[3], []]
STEP 3:
Add node value.
result[1].append(9)
result = [[3], [9]]
STEP 4:
Check the left child.
node.left is not None
FALSE.
Node 9 has no left child.
STEP 5:
Check the right child.
node.right is not None
FALSE.
Node 9 has no right child.
The recursive call for node 9 finishes.
IMPORTANT:
The function returns to the previous recursive call.
We return to node 3.
RECURSION CONTINUES AT NODE 3:
The left child has finished.
Now we check the right child.
node.right is not None
TRUE.
Visit the right child:
order(node.right, 1)
RECURSION CALL 3:
CURRENT NODE:
20
CURRENT LEVEL:
1
STEP 1:
Check:
len(result) == level
2 == 1
FALSE.
The list for level 1 already exists.
STEP 2:
Add node value.
result[1].append(20)
result = [[3], [9, 20]]
IMPORTANT:
We do not create another inner list.
We reuse result[1].
STEP 3:
Check the left child.
node.left is not None
TRUE.
Visit the left child:
order(node.left, 2)
RECURSION CALL 4:
CURRENT NODE:
15
CURRENT LEVEL:
2
STEP 1:
Check:
len(result) == level
2 == 2
TRUE.
STEP 2:
Create a new inner list.
result.append([])
result = [[3], [9, 20], []]
STEP 3:
Add node value.
result[2].append(15)
result = [[3], [9, 20], [15]]
STEP 4:
Check the left child.
node.left is not None
FALSE.
STEP 5:
Check the right child.
node.right is not None
FALSE.
The recursive call for node 15 finishes.
IMPORTANT:
We return to the previous recursive call.
We return to node 20.
RECURSION CONTINUES AT NODE 20:
The left child has finished.
Now check the right child.
node.right is not None
TRUE.
Visit the right child:
order(node.right, 2)
RECURSION CALL 5:
CURRENT NODE:
7
CURRENT LEVEL:
2
STEP 1:
Check:
len(result) == level
3 == 2
FALSE.
The list for level 2 already exists.
STEP 2:
Add node value.
result[2].append(7)
result = [[3], [9, 20], [15, 7]]
STEP 3:
Check the left child.
node.left is not None
FALSE.
STEP 4:
Check the right child.
node.right is not None
FALSE.
The recursive call for node 7 finishes.
All recursive calls are now complete.
FINAL RESULT:
result = [[3], [9, 20], [15, 7]]
RETURN:
[[3], [9, 20], [15, 7]]
7. HOW RECURSION WORKS IN THIS SOLUTION
--------------------------------------------------------
This is important to understand.
Our recursive function:
order(node, level)
calls itself for:
1. The left child.
2. The right child.
The function does not process all nodes at one level
before moving to the next level.
Instead, it follows one branch deeply.
This is DEPTH-FIRST SEARCH (DFS).
For our example, the visiting order is:
3 -> 9 -> 20 -> 15 -> 7
But the final output is:
[[3], [9, 20], [15, 7]]
WHY ARE THEY DIFFERENT?
Because visiting order and output grouping are different.
DFS determines WHEN nodes are visited.
The level variable determines WHERE their values are stored.
Example:
Node 15 is visited before node 7.
Both nodes belong to level 2.
Therefore, both values are stored in:
result[2]
IMPORTANT:
We use left-first DFS.
This ensures that nodes at the same level
are appended from left to right.
8. TIME COMPLEXITY
--------------------------------------------------------
O(N)
Where:
N = Total number of nodes in the binary tree.
There are two important operations.
1. VISITING TREE NODES
Every node is visited exactly once.
For every node, we:
1. Check whether its level exists.
2. Add its value to the corresponding list.
3. Check its left child.
4. Check its right child.
Therefore:
Total node visits = N
Time complexity = O(N)
2. APPENDING NODE VALUES
result[level].append(node.val)
Every node's value is appended exactly once.
There are N nodes.
Therefore:
Total append operations = N
Time complexity = O(N)
IMPORTANT:
The recursive function calls itself.
But recursion does not mean that every node
is visited multiple times.
Each node is processed exactly once.
Therefore:
TIME COMPLEXITY = O(N)
9. SPACE COMPLEXITY
--------------------------------------------------------
O(N) TOTAL SPACE
Where:
N = Total number of nodes in the binary tree.
There are two important sources of memory.
1. RESULT LIST
The result contains every node value.
If the tree has N nodes:
The result stores N values.
Therefore:
Result space = O(N)
2. RECURSION STACK
Every recursive call uses memory.
The maximum number of active recursive calls
depends on the height of the tree.
Let:
H = Height of the binary tree.
Therefore:
Recursion stack space = O(H)
EXAMPLE 1: BALANCED TREE
          3
         / \
        9   20
           /  \
          15   7
The tree height is approximately:
H = O(log N)
Recursion stack space = O(log N)
EXAMPLE 2: SKEWED TREE
    1
     \
      2
       \
        3
         \
          4
The tree height is:
H = O(N)
Recursion stack space = O(N)
TOTAL SPACE:
Result = O(N)
Recursion stack = O(H)
Therefore:
Total space = O(N + H)
Since H cannot exceed N:
TOTAL SPACE COMPLEXITY = O(N)
IMPORTANT:
If we exclude the output list:
Auxiliary space = O(H)
Worst-case auxiliary space = O(N)
10. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: EMPTY TREE
Input:
root = []
Expected:
[]
Reason:
There is no root node.
The function immediately returns an empty list.
EDGE CASE 2: ONLY ONE NODE
Input:
root = [1]
Expected:
[[1]]
Reason:
The root belongs to level 0.
EDGE CASE 3: TWO NODES
Input:
root = [1, 2]
Expected:
[[1], [2]]
Reason:
Node 1 belongs to level 0.
Node 2 belongs to level 1.
EDGE CASE 4: COMPLETE BINARY TREE
Input:
root = [1, 2, 3, 4, 5, 6, 7]
Expected:
[[1], [2, 3], [4, 5, 6, 7]]
Reason:
Level 0 = [1]
Level 1 = [2, 3]
Level 2 = [4, 5, 6, 7]
EDGE CASE 5: LEFT-SKEWED TREE
Input:
root = [1, 2, None, 3]
Expected:
[[1], [2], [3]]
Reason:
Every node has only a left child.
Each node belongs to a different level.
EDGE CASE 6: RIGHT-SKEWED TREE
Input:
root = [1, None, 2, None, 3]
Expected:
[[1], [2], [3]]
Reason:
Every node has only a right child.
Each node belongs to a different level.
EDGE CASE 7: LEFT AND RIGHT CHILDREN
Input:
root = [1, 2, 3]
Expected:
[[1], [2, 3]]
Reason:
The left child is visited first.
The right child is visited second.
EDGE CASE 8: IRREGULAR TREE
Input:
root = [3, 9, 20, None, None, 15, 7]
Expected:
[[3], [9, 20], [15, 7]]
Reason:
Some nodes do not have children.
The existing nodes are still grouped correctly.
11. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Input:
root = [3, 9, 20, None, None, 15, 7]
Expected:
[[3], [9, 20], [15, 7]]
Test 2:
Input:
root = []
Expected:
[]
Test 3:
Input:
root = [1]
Expected:
[[1]]
Test 4:
Input:
root = [1, 2]
Expected:
[[1], [2]]
Test 5:
Input:
root = [1, 2, 3, 4, 5, 6, 7]
Expected:
[[1], [2, 3], [4, 5, 6, 7]]
Test 6:
Input:
root = [1, 2, None, 3]
Expected:
[[1], [2], [3]]
Test 7:
Input:
root = [1, None, 2, None, 3]
Expected:
[[1], [2], [3]]
Test 8:
Input:
root = [1, 2, 3]
Expected:
[[1], [2, 3]]
Test 9:
Input:
root = [3, 9, 20, None, None, 15, 7]
Expected:
[[3], [9, 20], [15, 7]]
Test 10:
Input:
root = [1, 2, 3, 4, None, None, 5]
Expected:
[[1], [2, 3], [4, 5]]
========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand the Binary Tree Level Order Traversal problem.
[ ] I understand what a binary tree is.
[ ] I understand what the root node is.
[ ] I understand what a tree level represents.
[ ] I understand why the root belongs to level 0.
[ ] I understand what a nested list is.
[ ] I understand why we create an empty result list.
[ ] I understand what a recursive function is.
[ ] I understand the purpose of order(node, level).
[ ] I understand what node represents.
[ ] I understand what level represents.
[ ] I understand how len(result) works.
[ ] I understand why we use len(result) == level.
[ ] I understand how result.append([]) works.
[ ] I understand how result[level] accesses an inner list.
[ ] I understand how node.val accesses a node value.
[ ] I understand how append() adds values to a list.
[ ] I understand why we check node.left.
[ ] I understand why we check node.right.
[ ] I understand how recursive function calls work.
[ ] I understand why we use level + 1.
[ ] I understand why we visit the left child first.
[ ] I understand why we visit the right child second.
[ ] I understand how the recursion returns to previous calls.
[ ] I understand why DFS can produce level order output.
[ ] I understand the difference between visiting order and output order.
[ ] I understand how every node is visited exactly once.
[ ] I understand why time complexity is O(N).
[ ] I understand what recursion stack space means.
[ ] I understand why auxiliary space is O(H).
[ ] I understand why total space complexity is O(N).
[ ] I understand the empty tree edge case.
[ ] I can trace the complete recursive dry run.
[ ] I can write this solution without looking.
========================================================
"""
# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------
# Create a TreeNode class for local testing.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        # Store the node value
        self.val = val
        # Store the left child
        self.left = left
        # Store the right child
        self.right = right
# Convert a level-order list into a binary tree.
def buildTree(values):
    # Handle an empty input list
    if not values or values[0] is None:
        return None
    # Create the root node
    root = TreeNode(values[0])
    # Use a queue to build the tree
    queue = [root]
    # Track the current position in the input list
    i = 1
    # Continue while there are nodes to process
    while queue and i < len(values):
        # Remove the next parent node
        current = queue.pop(0)
        # Create its left child if a value exists
        if i < len(values) and values[i] is not None:
            current.left = TreeNode(values[i])
            queue.append(current.left)
        # Move to the next input position
        i += 1
        # Create its right child if a value exists
        if i < len(values) and values[i] is not None:
            current.right = TreeNode(values[i])
            queue.append(current.right)
        # Move to the next input position
        i += 1
    # Return the completed binary tree
    return root
# Create the solution object
solution = Solution()
# Define test cases
test_cases = [
    ([3, 9, 20, None, None, 15, 7], [[3], [9, 20], [15, 7]]),
    ([], []),
    ([1], [[1]]),
    ([1, 2], [[1], [2]]),
    ([1, 2, 3, 4, 5, 6, 7], [[1], [2, 3], [4, 5, 6, 7]]),
    ([1, 2, None, 3], [[1], [2], [3]]),
    ([1, None, 2, None, 3], [[1], [2], [3]]),
    ([1, 2, 3], [[1], [2, 3]]),
    ([3, 9, 20, None, None, 15, 7], [[3], [9, 20], [15, 7]]),
    ([1, 2, 3, 4, None, None, 5], [[1], [2, 3], [4, 5]])
]
# Count successful tests
passed = 0
print("BINARY TREE LEVEL ORDER TRAVERSAL - TEST RESULTS")
print("------------------------------------------------")
# Run every test case
for values, expected in test_cases:
    # Build the binary tree
    root = buildTree(values)
    # Execute the solution
    result = solution.levelOrder(root)
    # Display the input
    print("Input:", values)
    # Display the expected output
    print("Expected:", expected)
    # Display the actual output
    print("Actual:", result)
    # Compare actual and expected results
    if result == expected:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("------------------------------------------------")
# Display the final test results
print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")
