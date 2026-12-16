
"""
========================================================
PROBLEM: BALANCED BINARY TREE
TOPIC: BINARY TREE + RECURSION
APPROACH: DEPTH-FIRST SEARCH (DFS) + RECURSIVE HEIGHT CALCULATION
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given the root of a binary tree:
Determine whether the binary tree is height-balanced.
What does height-balanced mean?
A binary tree is height-balanced if:
For EVERY node in the tree:
The difference between the height of its left subtree
and the height of its right subtree is NOT greater than 1.
FORMULA:
ABS(LEFT HEIGHT - RIGHT HEIGHT) <= 1
IMPORTANT:
We must check EVERY node.
It is NOT enough to check only the root.
Example of a balanced tree:
        3
       / \
      9   20
          / \
         15  7
At the root:
Left height = 1
Right height = 2
Difference = 1
The other nodes are also balanced.
Therefore:
Output = True
Example of an unbalanced tree:
        1
       /
      2
     /
    3
   /
  4
At node 2:
Left height = 2
Right height = 0
Difference = 2
Since 2 > 1:
The tree is NOT height-balanced.
Therefore:
Output = False
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
root = [3, 9, 20, None, None, 15, 7]
Output:
True
Explanation:
The tree looks like:
        3
       / \
      9   20
          / \
         15  7
At node 3:
Left height = 1
Right height = 2
Difference = abs(1 - 2) = 1
At node 20:
Left height = 1
Right height = 1
Difference = abs(1 - 1) = 0
All other nodes are also balanced.
Therefore:
Output = True
Example 2:
Input:
root = [1, 2, 2, 3, 3, None, None, 4, 4]
Output:
False
Explanation:
The tree looks like:
          1
         / \
        2   2
       / \
      3   3
     / \
    4   4
At node 2:
Left height = 2
Right height = 1
Difference = 1
This node is balanced.
At the root:
Left height = 3
Right height = 1
Difference = 2
Since 2 > 1:
The root is NOT balanced.
Therefore:
Output = False
Example 3:
Input:
root = []
Output:
True
Explanation:
An empty binary tree is considered balanced.
There are no nodes that violate the balance condition.
Therefore:
Output = True
3. MY APPROACH: DFS + RECURSIVE HEIGHT CALCULATION
--------------------------------------------------------
I use two recursive functions:
1. isBalanced()
2. getHeight()
FUNCTION 1: isBalanced()
Its responsibility:
Determine whether the entire binary tree is balanced.
It performs the following operations:
1. Check whether the current node is None.
2. If the current node is None, return True.
3. Calculate the height of the left subtree.
4. Calculate the height of the right subtree.
5. Calculate the absolute difference between both heights.
6. If the difference is greater than 1, return False.
7. Recursively check the left subtree.
8. Recursively check the right subtree.
9. Return True only if both subtrees are balanced.
FUNCTION 2: getHeight()
Its responsibility:
Calculate the height of a subtree.
It performs the following operations:
1. Check whether the current node is None.
2. If the node is None, return 0.
3. Recursively calculate the left subtree height.
4. Recursively calculate the right subtree height.
5. Return the larger height plus 1.
FORMULA:
HEIGHT = MAX(LEFT HEIGHT, RIGHT HEIGHT) + 1
IMPORTANT:
The two functions have different responsibilities.
getHeight():
Calculates the height of a subtree.
isBalanced():
Checks whether the tree satisfies the balance condition.
WHY DO WE USE DFS?
DFS means Depth-First Search.
It explores a tree by going deeper into a branch before
returning to explore another branch.
Our recursive height calculation follows this pattern.
For example:
        1
       / \
      2   3
     /
    4
To calculate the height of node 1:
We first calculate the height of its left subtree.
Then we calculate the height of its right subtree.
Finally, we calculate the height of node 1.
This is recursive tree traversal.
4. PYTHON SOLUTION
--------------------------------------------------------
"""

# ------------------------------------------------------
# BINARY TREE NODE DEFINITION
# ------------------------------------------------------
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        # Store the value of the current node
        self.val = val
        # Store the reference to the left child
        self.left = left
        # Store the reference to the right child
        self.right = right


# ------------------------------------------------------
# BALANCED BINARY TREE SOLUTION
# ------------------------------------------------------
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        # An empty tree is considered balanced
        if root is None:
            return True
        # Calculate the height of the left subtree
        leftHeight = self.getHeight(root.left)
        # Calculate the height of the right subtree
        rightHeight = self.getHeight(root.right)
        # Check whether the height difference is greater than one
        if abs(leftHeight - rightHeight) > 1:
            return False
        # Both left and right subtrees must also be balanced
        return self.isBalanced(root.left) and self.isBalanced(root.right)

    def getHeight(self, node: TreeNode | None) -> int:
        # An empty subtree has height zero
        if node is None:
            return 0
        # Recursively calculate the height of the left subtree
        leftHeight = self.getHeight(node.left)
        # Recursively calculate the height of the right subtree
        rightHeight = self.getHeight(node.right)
        # Return the larger subtree height plus the current node
        return max(leftHeight, rightHeight) + 1


"""
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
A. BINARY TREE NODE DEFINITION
--------------------------------------------------------
class TreeNode:
Creates a class called TreeNode.
A TreeNode represents one node inside a binary tree.
A node contains three important components:
1. VALUE
2. LEFT CHILD
3. RIGHT CHILD
Example:
        10
       /  \
      5    15
Node 10 contains:
val = 10
left = reference to node 5
right = reference to node 15
IMPORTANT:
A binary tree node does not directly contain the entire tree.
It contains references to its children.
B. INITIALIZE THE NODE
--------------------------------------------------------
def __init__(self, val=0, left=None, right=None):
This is the constructor of the TreeNode class.
Python automatically calls __init__ when we create a node.
self:
Refers to the current node being created.
val=0:
The default value is zero if no value is provided.
left=None:
The default left child is None.
right=None:
The default right child is None.
Example:
node = TreeNode(10)
This creates:
       10
      /  \
   None  None
C. STORE THE NODE VALUE
--------------------------------------------------------
self.val = val
Stores the value inside the current node.
Example:
node = TreeNode(10)
node.val = 10
D. STORE THE LEFT CHILD
--------------------------------------------------------
self.left = left
Stores a reference to the left child.
Example:
leftNode = TreeNode(5)
root = TreeNode(10, leftNode)
The tree becomes:
       10
      /
     5
E. STORE THE RIGHT CHILD
--------------------------------------------------------
self.right = right
Stores a reference to the right child.
Example:
rightNode = TreeNode(15)
root = TreeNode(10, None, rightNode)
The tree becomes:
       10
         \
          15
F. CREATE THE SOLUTION CLASS
--------------------------------------------------------
class Solution:
Creates the class containing our algorithm.
LeetCode commonly uses this structure.
G. UNDERSTAND THE FUNCTION SIGNATURE
--------------------------------------------------------
def isBalanced(self, root: TreeNode | None) -> bool:
Creates a function called isBalanced.
self:
Refers to the current Solution object.
root:
Represents the root node of the binary tree.
TreeNode | None:
Means root can contain:
1. A TreeNode object.
2. None, when the tree or subtree is empty.
-> bool:
Means the function returns a Boolean value.
The possible results are:
True
False
H. CHECK THE BASE CASE IN isBalanced()
--------------------------------------------------------
if root is None:
    return True
THIS IS OUR BASE CASE.
What is a base case?
A base case is a condition that stops recursive calls.
Without a base case, recursion would continue until
Python reaches its recursion limit.
What does root is None mean?
It means the current subtree does not contain a node.
Why return True?
An empty tree is considered balanced.
Example:
root = None
Output:
True
IMPORTANT:
The base case is essential to recursive tree algorithms.
I. CALCULATE THE LEFT SUBTREE HEIGHT
--------------------------------------------------------
leftHeight = self.getHeight(root.left)
This line calls another method in the Solution class.
self.getHeight():
Calls the getHeight method using the current Solution object.
root.left:
Accesses the left child of the current node.
Example:
        10
       /  \
      5    15
When root is node 10:
root.left points to node 5.
Therefore:
leftHeight = self.getHeight(node 5)
The getHeight function calculates the height of node 5's subtree.
IMPORTANT:
We do not simply count the left child.
We calculate the height of its entire subtree.
J. CALCULATE THE RIGHT SUBTREE HEIGHT
--------------------------------------------------------
rightHeight = self.getHeight(root.right)
This performs the same operation on the right subtree.
Example:
        10
       /  \
      5    15
When root is node 10:
root.right points to node 15.
Therefore:
rightHeight = self.getHeight(node 15)
K. CALCULATE THE HEIGHT DIFFERENCE
--------------------------------------------------------
if abs(leftHeight - rightHeight) > 1:
    return False
This is the main balance condition.
Let's understand each part.
PART 1: leftHeight - rightHeight
Subtracts the right subtree height from the left subtree height.
Example:
leftHeight = 3
rightHeight = 1
Calculation:
3 - 1 = 2
PART 2: abs()
abs() is a built-in Python function.
It returns the absolute value of a number.
An absolute value removes the negative sign.
Examples:
abs(3) = 3
abs(-3) = 3
abs(0) = 0
Why do we use abs()?
Because we do not care which subtree is taller.
We only care about the size of the difference.
Example 1:
leftHeight = 3
rightHeight = 1
abs(3 - 1) = 2
Example 2:
leftHeight = 1
rightHeight = 3
abs(1 - 3) = 2
Both situations have the same height difference.
PART 3: > 1
Checks whether the difference is greater than one.
The balance condition is:
abs(leftHeight - rightHeight) <= 1
Therefore, if the difference is greater than one:
The current node is unbalanced.
PART 4: return False
Immediately returns False.
We do not need to check further once we have found
a node that violates the balance condition.
Example:
leftHeight = 3
rightHeight = 1
abs(3 - 1) = 2
2 > 1
Result:
False
IMPORTANT:
We must check this condition at every node.
Checking only the root is not sufficient.
L. RECURSIVELY CHECK THE LEFT AND RIGHT SUBTREES
--------------------------------------------------------
return self.isBalanced(root.left) and self.isBalanced(root.right)
THIS IS THE SECOND MOST IMPORTANT LINE.
Let's understand each part.
PART 1: self.isBalanced(root.left)
Calls isBalanced again for the left subtree.
This means:
Check whether the entire left subtree is balanced.
PART 2: self.isBalanced(root.right)
Calls isBalanced again for the right subtree.
This means:
Check whether the entire right subtree is balanced.
PART 3: and
Python's logical AND operator.
AND returns True only when both conditions are True.
Truth table:
True and True = True
True and False = False
False and True = False
False and False = False
Why do we need AND?
Because a binary tree is balanced only if:
1. The current node is balanced.
2. Its left subtree is balanced.
3. Its right subtree is balanced.
IMPORTANT:
The current node has already passed the height difference check.
Now we must verify its children.
Example:
        1
       / \
      2   3
     /
    4
Suppose node 1 is balanced.
We still need to check node 2 and node 3.
A balanced root does not automatically mean
the entire tree is balanced.
M. UNDERSTAND THE getHeight FUNCTION
--------------------------------------------------------
def getHeight(self, node: TreeNode | None) -> int:
Creates a method that calculates subtree height.
node:
Represents the root of the subtree whose height we want.
-> int:
The function returns an integer.
Examples:
Empty subtree = 0
One node = 1
Two levels = 2
Three levels = 3
N. BASE CASE INSIDE getHeight()
--------------------------------------------------------
if node is None:
    return 0
This is the stopping condition of height recursion.
Why return zero?
Because an empty subtree has height zero.
Example:
        10
       /
      None
The height of the missing left subtree is:
0
This allows the parent node to calculate its height.
O. CALCULATE THE LEFT HEIGHT
--------------------------------------------------------
leftHeight = self.getHeight(node.left)
Recursively calculates the height of the left subtree.
Example:
        10
       /
      5
     /
    2
When node is 10:
getHeight(node.left) calculates the height of node 5's subtree.
P. CALCULATE THE RIGHT HEIGHT
--------------------------------------------------------
rightHeight = self.getHeight(node.right)
Recursively calculates the height of the right subtree.
If the right child is None:
The result is zero.
Q. RETURN THE HEIGHT
--------------------------------------------------------
return max(leftHeight, rightHeight) + 1
THIS IS THE MAIN HEIGHT FORMULA.
Let's understand each part.
PART 1: max()
max() is a built-in Python function.
It returns the larger of two values.
Example:
max(2, 3) = 3
PART 2: leftHeight and rightHeight
These represent the heights of the two child subtrees.
Example:
leftHeight = 2
rightHeight = 1
max(2, 1) = 2
PART 3: + 1
Why add one?
Because we must count the current node itself.
Example:
        10
       /
      5
     /
    2
The left subtree has height 2.
The right subtree has height 0.
The height of node 10 is:
max(2, 0) + 1
= 2 + 1
= 3
IMPORTANT:
We calculate height from the bottom of the tree upward.
This is why recursion is useful.
6. COMPLETE DRY RUN
--------------------------------------------------------
Input:
        3
       / \
      9   20
          / \
         15  7
Expected output:
True
INITIAL FUNCTION CALL:
isBalanced(node 3)
root = 3
STEP 1: CHECK BASE CASE
root is None?
No.
Continue.
STEP 2: CALCULATE LEFT HEIGHT
leftHeight = getHeight(node 9)
Inside getHeight(node 9):
node is None?
No.
Calculate left subtree:
getHeight(None) = 0
Calculate right subtree:
getHeight(None) = 0
Return:
max(0, 0) + 1 = 1
Therefore:
leftHeight = 1
STEP 3: CALCULATE RIGHT HEIGHT
rightHeight = getHeight(node 20)
Inside getHeight(node 20):
node is None?
No.
Calculate left subtree:
getHeight(node 15)
Node 15:
Left height = 0
Right height = 0
Height:
max(0, 0) + 1 = 1
Calculate right subtree:
getHeight(node 7)
Node 7:
Left height = 0
Right height = 0
Height:
max(0, 0) + 1 = 1
Now return the height of node 20:
max(1, 1) + 1 = 2
Therefore:
rightHeight = 2
STEP 4: CHECK NODE 3
leftHeight = 1
rightHeight = 2
Difference:
abs(1 - 2) = 1
Compare:
1 > 1
FALSE.
Node 3 is balanced.
STEP 5: CHECK LEFT SUBTREE
Call:
isBalanced(node 9)
Node 9:
Left height = 0
Right height = 0
Difference:
abs(0 - 0) = 0
0 > 1
FALSE.
Now check:
isBalanced(None) and isBalanced(None)
Both return True.
Therefore:
isBalanced(node 9) = True
STEP 6: CHECK RIGHT SUBTREE
Call:
isBalanced(node 20)
Node 20:
Left height = 1
Right height = 1
Difference:
abs(1 - 1) = 0
0 > 1
FALSE.
Now check its children.
isBalanced(node 15) = True
isBalanced(node 7) = True
Therefore:
isBalanced(node 20) = True
STEP 7: COMBINE THE RESULTS
Return statement at node 3:
True and True
Result:
True
FINAL RESULT:
isBalanced(root) = True
The binary tree is height-balanced.
7. DRY RUN OF AN UNBALANCED TREE
--------------------------------------------------------
Input:
        1
       /
      2
     /
    3
   /
  4
Expected output:
False
STEP 1: CHECK NODE 1
Calculate left height:
getHeight(node 2) = 3
Calculate right height:
getHeight(None) = 0
Difference:
abs(3 - 0) = 3
Compare:
3 > 1
TRUE.
Immediately return:
False
IMPORTANT:
We do not need to check the remaining subtrees.
We have already found an unbalanced node.
FINAL RESULT:
False
8. WHY THIS IS A DEPTH-FIRST SEARCH APPROACH
--------------------------------------------------------
DFS means Depth-First Search.
It explores one branch deeply before returning to another branch.
Our getHeight() method uses recursion to explore subtrees.
Example:
        1
       / \
      2   3
     /
    4
To calculate the height of node 1:
1. Explore node 2.
2. Explore node 4.
3. Return the height of node 2.
4. Explore node 3.
5. Return the height of node 3.
6. Calculate the height of node 1.
IMPORTANT:
The height calculation is a postorder-style traversal.
Postorder means:
LEFT SUBTREE -> RIGHT SUBTREE -> CURRENT NODE
Why is this useful?
Because we cannot calculate a parent's height until
we know the heights of its children.
9. RECURSION AND CALL STACK
--------------------------------------------------------
Every recursive function call creates a new function execution.
Python manages active function calls using the call stack.
Example:
getHeight(node 1)
    getHeight(node 2)
        getHeight(node 3)
            getHeight(None)
When a base case is reached:
The function returns.
The previous function call continues.
This process is called unwinding recursion.
IMPORTANT:
A recursive call does not erase the previous call.
Each call has its own local variables.
For example:
leftHeight
rightHeight
belong to the current execution of getHeight().
10. TIME COMPLEXITY
--------------------------------------------------------
O(N^2) WORST CASE
Where:
N = Number of nodes in the binary tree.
Why is the worst-case time complexity O(N^2)?
Because the algorithm calculates subtree heights repeatedly.
Let's understand.
1. getHeight()
Calculates the height of a subtree.
In the worst case, it may visit every node in that subtree.
2. isBalanced()
Calls getHeight() for the left subtree.
Calls getHeight() for the right subtree.
Then recursively checks both subtrees.
This causes repeated work.
EXAMPLE: A SKEWED TREE
1
|
2
|
3
|
4
|
5
At node 1:
getHeight() visits approximately 4 nodes.
At node 2:
getHeight() visits approximately 3 nodes.
At node 3:
getHeight() visits approximately 2 nodes.
At node 4:
getHeight() visits approximately 1 node.
Total work is proportional to:
4 + 3 + 2 + 1
This is:
N * (N - 1) / 2
Therefore:
TIME COMPLEXITY = O(N^2)
BEST CASE:
If the root is immediately found to be unbalanced,
the algorithm may stop after the height calculations.
The worst-case complexity remains O(N^2).
IMPORTANT:
The algorithm is correct.
However, it performs unnecessary repeated calculations.
11. SPACE COMPLEXITY
--------------------------------------------------------
O(H)
Where:
H = Height of the binary tree.
Why?
Because recursion uses the call stack.
In the worst case:
A skewed tree has height N.
The recursive calls can reach N levels.
Therefore:
Worst-case space = O(N)
For a balanced binary tree:
Height is approximately O(log N).
Therefore:
Space = O(log N)
FINAL SPACE COMPLEXITY:
O(H)
Worst case:
O(N)
IMPORTANT:
The TreeNode objects are part of the input.
They are not counted as additional algorithm space.
The recursive call stack is the main additional memory.
12. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: EMPTY TREE
Input:
root = None
Expected:
True
Reason:
An empty tree is considered balanced.
EDGE CASE 2: ONE NODE
Input:
    5
Expected:
True
Reason:
Left height = 0
Right height = 0
Difference = 0
EDGE CASE 3: TWO CHILDREN
Input:
      1
     / \
    2   3
Expected:
True
Reason:
Both subtree heights are equal.
EDGE CASE 4: LEFT-HEAVY BUT BALANCED
Input:
      1
     /
    2
Expected:
True
Reason:
Left height = 1
Right height = 0
Difference = 1
EDGE CASE 5: RIGHT-HEAVY BUT BALANCED
Input:
    1
     \
      2
Expected:
True
Reason:
Left height = 0
Right height = 1
Difference = 1
EDGE CASE 6: LEFT-HEAVY AND UNBALANCED
Input:
      1
     /
    2
   /
  3
Expected:
False
Reason:
At node 1:
Left height = 2
Right height = 0
Difference = 2
EDGE CASE 7: RIGHT-HEAVY AND UNBALANCED
Input:
    1
     \
      2
       \
        3
Expected:
False
Reason:
At node 1:
Left height = 0
Right height = 2
Difference = 2
EDGE CASE 8: BALANCED ROOT BUT UNBALANCED SUBTREE
Input:
        1
       / \
      2   3
     /
    4
   /
  5
Expected:
False
Reason:
At the root:
Left height = 3
Right height = 1
Difference = 2
Also, node 2 is unbalanced.
IMPORTANT:
Every node must satisfy the balance condition.
EDGE CASE 9: PERFECTLY BALANCED TREE
Input:
          1
        /   \
       2     3
      / \   / \
     4   5 6   7
Expected:
True
Reason:
Every node has equal left and right subtree heights.
EDGE CASE 10: DIFFERENCE EXACTLY ONE
Input:
        1
       / \
      2   3
     /
    4
Expected:
True
Reason:
At node 2:
Left height = 1
Right height = 0
Difference = 1
A difference of exactly one is allowed.
13. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Empty tree
Expected: True
Test 2:
One node
Expected: True
Test 3:
Two children
Expected: True
Test 4:
Left-heavy but balanced
Expected: True
Test 5:
Right-heavy but balanced
Expected: True
Test 6:
Left-heavy and unbalanced
Expected: False
Test 7:
Right-heavy and unbalanced
Expected: False
Test 8:
Balanced root but unbalanced subtree
Expected: False
Test 9:
Perfectly balanced tree
Expected: True
Test 10:
Difference exactly one
Expected: True
14. SOFTWARE ENGINEERING CONCEPTS
--------------------------------------------------------
A. SEPARATION OF RESPONSIBILITIES
We have two functions:
isBalanced()
getHeight()
Each function has a different responsibility.
getHeight():
Calculates a subtree's height.
isBalanced():
Determines whether the tree satisfies the balance condition.
Why is this useful?
Each function has a clear responsibility.
This makes the code easier to understand, test and maintain.
B. RECURSIVE CONTROL FLOW
The function calls itself.
This creates a recursive execution path.
The call stack tracks the active function calls.
Understanding this is important when debugging recursive systems.
C. BASE CASE
The base case stops recursion.
Without it, the recursive function would not terminate correctly.
D. INPUT DATA STRUCTURE
The binary tree consists of interconnected TreeNode objects.
Each node contains references to its children.
This is an example of a reference-based data structure.
E. COMPUTATIONAL TRADE-OFF
The current solution is easy to understand.
However, it recalculates subtree heights.
This increases execution time.
A more efficient approach calculates height and balance together.
That optimized approach can achieve O(N) time.
F. RECURSION DEPTH
A deeply skewed tree can produce many recursive calls.
Python has a recursion limit.
Very deep trees can therefore cause RecursionError.
This is an important practical limitation.
15. OPTIMIZED ENGINEERING IMPROVEMENT
--------------------------------------------------------
The original Java solution separates two operations:
1. Calculate subtree height.
2. Check whether the subtree is balanced.
The problem:
We repeatedly calculate heights.
Can we calculate height and balance in one traversal?
YES.
We can use a special return value.
For example:
-1 = The subtree is unbalanced.
0 or greater = The subtree's height.
OPTIMIZED APPROACH:
1. Recursively process the left subtree.
2. If the left subtree returns -1, return -1 immediately.
3. Recursively process the right subtree.
4. If the right subtree returns -1, return -1 immediately.
5. Compare both heights.
6. If the difference is greater than one, return -1.
7. Otherwise, return the current subtree height.
The final function checks:
Whether the returned result is -1.
If it is -1:
The tree is unbalanced.
Otherwise:
The tree is balanced.
WHY IS THIS BETTER?
Each node is visited only once.
We do not repeatedly calculate subtree heights.
Optimized time complexity:
O(N)
Optimized space complexity:
O(H)
IMPORTANT:
This is an engineering improvement over the supplied Java algorithm.
The main solution above intentionally preserves your original algorithm.
========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand the Balanced Binary Tree problem.
[ ] I understand what height-balanced means.
[ ] I understand the difference between height and depth.
[ ] I understand what a binary tree node contains.
[ ] I understand TreeNode and its constructor.
[ ] I understand self.
[ ] I understand root and node references.
[ ] I understand what None represents.
[ ] I understand the Solution class.
[ ] I understand the isBalanced() function.
[ ] I understand the getHeight() function.
[ ] I understand why we need two functions.
[ ] I understand why an empty tree is balanced.
[ ] I understand the base case.
[ ] I understand recursive function calls.
[ ] I understand how leftHeight is calculated.
[ ] I understand how rightHeight is calculated.
[ ] I understand the abs() function.
[ ] I understand why the height difference must be <= 1.
[ ] I understand why every node must be checked.
[ ] I understand the Python and operator.
[ ] I understand how recursion checks both subtrees.
[ ] I understand max(leftHeight, rightHeight) + 1.
[ ] I understand why we add 1 to the height.
[ ] I understand DFS.
[ ] I understand postorder traversal.
[ ] I understand the recursive call stack.
[ ] I understand how recursion unwinds.
[ ] I understand the complete dry run.
[ ] I understand the unbalanced tree dry run.
[ ] I understand the O(N^2) worst-case time complexity.
[ ] I understand why repeated height calculations are expensive.
[ ] I understand the O(H) space complexity.
[ ] I understand Python recursion limitations.
[ ] I understand the optimized O(N) approach.
[ ] I can explain the Java-to-Python conversion.
[ ] I can write the solution without looking.
========================================================
"""

# ------------------------------------------------------
# HELPER FUNCTION: BUILD A BINARY TREE FROM A LIST
# ------------------------------------------------------
def buildTree(values):
    # An empty list represents an empty tree
    if not values:
        return None
    # Create the root node
    root = TreeNode(values[0])
    # Store nodes in a queue for level-order construction
    queue = [root]
    # Track the current position in the input list
    i = 1
    # Process nodes until all input values are consumed
    while queue and i < len(values):
        # Remove the next parent node from the queue
        current = queue.pop(0)
        # Create the left child if a value is available
        if i < len(values) and values[i] is not None:
            current.left = TreeNode(values[i])
            queue.append(current.left)
        # Move to the next input position
        i += 1
        # Create the right child if a value is available
        if i < len(values) and values[i] is not None:
            current.right = TreeNode(values[i])
            queue.append(current.right)
        # Move to the next input position
        i += 1
    # Return the root of the constructed tree
    return root


# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------
solution = Solution()
test_cases = [
    ([], True),
    ([5], True),
    ([1, 2, 3], True),
    ([1, 2, None], True),
    ([1, None, 2], True),
    ([1, 2, None, 3], False),
    ([1, None, 2, None, 3], False),
    ([1, 2, 3, 4, None, None, None, 5], False),
    ([1, 2, 3, 4, 5, 6, 7], True),
    ([1, 2, 3, 4, None, None, None], True),
    ([3, 9, 20, None, None, 15, 7], True),
    ([1, 2, 2, 3, 3, None, None, 4, 4], False),
    ([1, 2, 3, 4, 5, None, None], True),
    ([1, 2, 3, 4, None, None, None], True)
]
passed = 0
print("BALANCED BINARY TREE - TEST RESULTS")
print("----------------------------------------------")
for values, expected in test_cases:
    root = buildTree(values)
    result = solution.isBalanced(root)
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
