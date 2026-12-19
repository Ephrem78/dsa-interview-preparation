r"""
========================================================
PROBLEM: LOWEST COMMON ANCESTOR OF A BINARY SEARCH TREE
LEETCODE: 235
TOPIC: BINARY SEARCH TREE + RECURSION
APPROACH: RECURSIVE BST TRAVERSAL
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given the root of a Binary Search Tree (BST) and two nodes
called p and q:
Find their Lowest Common Ancestor (LCA).
WHAT IS A BINARY SEARCH TREE?
A Binary Search Tree follows three important rules:
1. Every value in the left subtree is smaller than the root.
2. Every value in the right subtree is greater than the root.
3. Both left and right subtrees must also follow BST rules.
Example:
        6
       / \
      2   8
     / \ / \
    0  4 7  9
      / \
     3   5
WHAT IS AN ANCESTOR?
An ancestor is a node that appears above another node
along the path from the root.
WHAT IS THE LOWEST COMMON ANCESTOR?
The Lowest Common Ancestor is the lowest node in the tree
that has both p and q as descendants.
IMPORTANT:
A node can be considered a descendant of itself.
Example:
        6
       / \
      2   8
     / \
    0   4
       / \
      3   5
If:
p = 2
q = 8
LCA = 6
If:
p = 3
q = 5
LCA = 4
If:
p = 2
q = 4
LCA = 2
WHY?
Because node 2 is itself an ancestor of node 4.
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
EXAMPLE 1:
Input:
root = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]
p = 2
q = 8
Output:
6
Explanation:
Start at node 6.
Node 2 is smaller than 6.
Node 8 is greater than 6.
They are on opposite sides of node 6.
Therefore:
LCA = 6
EXAMPLE 2:
Input:
root = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]
p = 2
q = 4
Output:
2
Explanation:
Both nodes are located in the left subtree of 6.
Move left from 6.
We reach node 2.
Node 2 is p itself.
Node 4 is inside the right subtree of 2.
Therefore:
LCA = 2
EXAMPLE 3:
Input:
root = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]
p = 3
q = 5
Output:
4
Explanation:
Both nodes are greater than 2.
Move to the right child of 2.
We reach node 4.
Node 3 is smaller than 4.
Node 5 is greater than 4.
They are on opposite sides of node 4.
Therefore:
LCA = 4
3. MY APPROACH: RECURSIVE BST TRAVERSAL
--------------------------------------------------------
I use one main concept:
1. BINARY SEARCH TREE PROPERTY
2. RECURSION
3. COMPARISON OF NODE VALUES
IMPORTANT:
We do not need to visit every node.
We use the BST ordering property to determine which
subtree contains both target nodes.
MY STEPS:
1. Start at the root node.
2. Get the value of the current root.
3. Get the value of node p.
4. Get the value of node q.
5. Compare both target values with the current root value.
6. If both p and q are greater than the current root:
   a. Both nodes must be in the right subtree.
   b. Recursively search the right subtree.
7. If both p and q are smaller than the current root:
   a. Both nodes must be in the left subtree.
   b. Recursively search the left subtree.
8. Otherwise:
   a. The nodes are on opposite sides of the current root,
      or one of the nodes is the current root itself.
   b. Return the current root.
9. Continue until the Lowest Common Ancestor is found.
WHY DOES THIS WORK?
A BST gives us information about the location of values.
If both values are greater than the current root:
They must be in the right subtree.
If both values are smaller than the current root:
They must be in the left subtree.
If neither condition is true:
The current root is where their paths meet.
This is the Lowest Common Ancestor.
4. JAVA CODE CONVERSION TO PYTHON
--------------------------------------------------------
ORIGINAL JAVA CODE:
class Solution {
    public TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {
        int parentval = root.val;
        int pVal = p.val;
        int qVal = q.val;
        if(pVal > parentval && qVal > parentval){
            return lowestCommonAncestor(root.right, p, q);
        }
        if(pVal < parentval && qVal < parentval){
            return lowestCommonAncestor(root.left, p, q);
        }
        else{
            return root;
        }
    }
}
PYTHON CONVERSION:
class Solution:
    def lowestCommonAncestor(self, root, p, q):
        parentval = root.val
        pVal = p.val
        qVal = q.val
        if pVal > parentval and qVal > parentval:
            return self.lowestCommonAncestor(root.right, p, q)
        if pVal < parentval and qVal < parentval:
            return self.lowestCommonAncestor(root.left, p, q)
        else:
            return root
IMPORTANT JAVA-TO-PYTHON DIFFERENCES:
1. Java uses curly braces {} to define code blocks.
   Python uses indentation.
2. Java uses && for logical AND.
   Python uses and.
3. Java uses this to access methods of the current object.
   Python uses self.
4. Java uses:
   lowestCommonAncestor(...)
   Python uses:
   self.lowestCommonAncestor(...)
5. Python does not require semicolons at the end of statements.
5. COMPLETE PYTHON SOLUTION
--------------------------------------------------------
"""
# LeetCode provides TreeNode automatically.
# We define it here to make this file independently runnable.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def lowestCommonAncestor(self, root, p, q):
        # Base case: Stop if the current root is None
        if root is None:
            return None
        # Get the value of the current root node
        parentval = root.val
        # Get the value of the first target node
        pVal = p.val
        # Get the value of the second target node
        qVal = q.val
        # If both target nodes are greater than the current root
        if pVal > parentval and qVal > parentval:
            # Search recursively in the right subtree
            return self.lowestCommonAncestor(root.right, p, q)
        # If both target nodes are smaller than the current root
        elif pVal < parentval and qVal < parentval:
            # Search recursively in the left subtree
            return self.lowestCommonAncestor(root.left, p, q)
        # Otherwise, the current root is the Lowest Common Ancestor
        else:
            return root

r"""
6. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
class Solution:
Creates a class called Solution.
LeetCode commonly uses this class structure.
def lowestCommonAncestor(self, root, p, q):
Creates a function called lowestCommonAncestor.
The function receives three important arguments:
1. root:
   The current root node of the BST.
2. p:
   The first target node.
3. q:
   The second target node.
self:
Refers to the current object of the Solution class.
WHY DO WE USE self?
Because we need to call the same method recursively
through the current Solution object.
A. GET THE CURRENT ROOT VALUE
--------------------------------------------------------
parentval = root.val
Gets the value stored inside the current root node.
Example:
root.val = 6
Therefore:
parentval = 6
IMPORTANT:
root is a TreeNode object.
root.val accesses its stored value.
B. GET THE FIRST TARGET VALUE
--------------------------------------------------------
pVal = p.val
Gets the value stored in the first target node.
Example:
p.val = 2
Therefore:
pVal = 2
C. GET THE SECOND TARGET VALUE
--------------------------------------------------------
qVal = q.val
Gets the value stored in the second target node.
Example:
q.val = 8
Therefore:
qVal = 8
WHY DO WE STORE THESE VALUES?
Because we need to compare both target nodes with
the current root.
For example:
parentval = 6
pVal = 2
qVal = 8
D. CHECK WHETHER BOTH TARGET NODES ARE GREATER
--------------------------------------------------------
if pVal > parentval and qVal > parentval:
This condition contains two comparisons.
PART 1:
pVal > parentval
Asks:
Is the first target node greater than the current root?
Example:
2 > 6
Result:
False
PART 2:
qVal > parentval
Asks:
Is the second target node greater than the current root?
Example:
8 > 6
Result:
True
PART 3:
and
The Python and operator requires both conditions to be True.
Example:
True and True = True
True and False = False
False and True = False
False and False = False
WHY DO WE CHECK BOTH NODES?
Because we want to know whether both target nodes
are located in the right subtree.
BST PROPERTY:
Every value in the right subtree is greater than
the current root.
Example:
        6
       / \
      2   8
         / \
        7   9
If:
p = 8
q = 9
Both values are greater than 6.
Therefore:
Both nodes are in the right subtree.
E. RECURSIVELY SEARCH THE RIGHT SUBTREE
--------------------------------------------------------
return self.lowestCommonAncestor(root.right, p, q)
This is the recursive call.
Let's understand each part.
PART 1:
root.right
Gets the right child of the current root.
Example:
        6
       / \
      2   8
If root is 6:
root.right points to node 8.
PART 2:
self.lowestCommonAncestor(...)
Calls the same function again.
This time, the search starts from the right child.
PART 3:
p, q
We keep the same target nodes.
We only change the current root.
Example:
Original call:
lowestCommonAncestor(6, 8, 9)
Recursive call:
lowestCommonAncestor(8, 8, 9)
WHY DO WE USE return?
Because we want to return the result of the recursive call
back through the previous function calls.
IMPORTANT:
We do not need to search the left subtree.
The BST property already tells us both nodes are
in the right subtree.
F. CHECK WHETHER BOTH TARGET NODES ARE SMALLER
--------------------------------------------------------
if pVal < parentval and qVal < parentval:
This condition checks whether both target nodes
are smaller than the current root.
Example:
parentval = 6
pVal = 2
qVal = 4
Comparisons:
2 < 6 = True
4 < 6 = True
Therefore:
Both nodes are in the left subtree.
WHY?
Because every value in the left subtree of a BST
is smaller than the current root.
G. RECURSIVELY SEARCH THE LEFT SUBTREE
--------------------------------------------------------
return self.lowestCommonAncestor(root.left, p, q)
root.left:
Gets the left child of the current root.
Example:
        6
       /
      2
If root is 6:
root.left points to node 2.
The recursive call becomes:
self.lowestCommonAncestor(node_2, p, q)
We continue searching from node 2.
IMPORTANT:
We keep p and q unchanged.
We only move the current root to the left child.
H. FIND THE LOWEST COMMON ANCESTOR
--------------------------------------------------------
else:
    return root
This is the most important decision in the algorithm.
The else block executes when neither of the previous
two conditions is True.
There are two possible situations.
SITUATION 1: TARGET NODES ARE ON OPPOSITE SIDES
Example:
        6
       / \
      2   8
p = 2
q = 8
Comparisons:
2 > 6 = False
8 > 6 = True
Both greater?
False.
Both smaller?
False.
Therefore:
return root
Result:
6
SITUATION 2: ONE TARGET NODE IS THE CURRENT ROOT
Example:
        6
       /
      2
     /
    0
p = 2
q = 0
Current root:
2
Comparisons:
pVal = 2
qVal = 0
parentval = 2
Check:
2 > 2 = False
0 > 2 = False
Check:
2 < 2 = False
0 < 2 = True
Neither condition is True.
Therefore:
return root
Result:
2
IMPORTANT:
A node is allowed to be its own descendant.
Therefore, returning the current root is correct.
7. COMPLETE DRY RUN
--------------------------------------------------------
Input:
        6
       / \
      2   8
     / \ / \
    0  4 7  9
      / \
     3   5
p = 2
q = 8
INITIAL CALL:
lowestCommonAncestor(root, p, q)
CURRENT ROOT:
root.val = 6
pVal = 2
qVal = 8
FIRST CONDITION:
pVal > parentval and qVal > parentval
2 > 6 = False
8 > 6 = True
False and True = False
Therefore:
Do not move right.
SECOND CONDITION:
pVal < parentval and qVal < parentval
2 < 6 = True
8 < 6 = False
True and False = False
Therefore:
Do not move left.
ELSE:
Neither condition is True.
Return the current root.
return root
FINAL RESULT:
6
LCA = 6
COMPLETE DRY RUN 2
--------------------------------------------------------
Input:
p = 3
q = 5
INITIAL CALL:
Current root = 6
pVal = 3
qVal = 5
FIRST CONDITION:
3 > 6 = False
5 > 6 = False
Both greater?
False.
SECOND CONDITION:
3 < 6 = True
5 < 6 = True
Both smaller?
True.
RECURSIVE CALL:
self.lowestCommonAncestor(root.left, p, q)
Move left.
CURRENT ROOT:
2
pVal = 3
qVal = 5
FIRST CONDITION:
3 > 2 = True
5 > 2 = True
Both greater?
True.
RECURSIVE CALL:
self.lowestCommonAncestor(root.right, p, q)
Move right.
CURRENT ROOT:
4
pVal = 3
qVal = 5
FIRST CONDITION:
3 > 4 = False
5 > 4 = True
Both greater?
False.
SECOND CONDITION:
3 < 4 = True
5 < 4 = False
Both smaller?
False.
ELSE:
Neither condition is True.
Return the current root.
return root
FINAL RESULT:
4
LCA = 4
COMPLETE DRY RUN 3
--------------------------------------------------------
Input:
p = 2
q = 4
INITIAL CALL:
Current root = 6
pVal = 2
qVal = 4
FIRST CONDITION:
2 > 6 = False
4 > 6 = False
SECOND CONDITION:
2 < 6 = True
4 < 6 = True
Both smaller?
True.
Move left.
RECURSIVE CALL:
Current root = 2
pVal = 2
qVal = 4
FIRST CONDITION:
2 > 2 = False
4 > 2 = True
Both greater?
False.
SECOND CONDITION:
2 < 2 = False
4 < 2 = False
Both smaller?
False.
ELSE:
Return the current root.
FINAL RESULT:
2
LCA = 2
8. WHY THIS IS A BST SEARCH ALGORITHM
--------------------------------------------------------
A normal binary tree does not guarantee that smaller
values are on the left and larger values are on the right.
A Binary Search Tree guarantees this ordering.
That is why we can eliminate an entire subtree
during each recursive call.
Example:
        6
       / \
      2   8
     / \ / \
    0  4 7  9
If both target values are greater than 6:
We only search the right subtree.
If both target values are smaller than 6:
We only search the left subtree.
If the targets are on opposite sides:
We found their Lowest Common Ancestor.
IMPORTANT:
We do not need to compare every node.
We follow only one path from the root.
9. TIME COMPLEXITY
--------------------------------------------------------
O(H)
Where:
H = Height of the Binary Search Tree.
WHY O(H)?
Each recursive call moves down by one level.
At each level, we perform:
1. Three variable assignments.
2. Two comparisons.
3. At most one recursive call.
We do not visit both subtrees.
Therefore:
Time complexity = O(H)
CASE 1: BALANCED BST
Example:
          8
        /   \
       4     12
      / \    / \
     2   6  10  14
A balanced BST has approximately:
H = log2(N)
Therefore:
TIME COMPLEXITY = O(log N)
CASE 2: SKEWED BST
Example:
    1
     \
      2
       \
        3
         \
          4
A skewed BST behaves like a linked list.
Its height can become:
H = N
Therefore:
TIME COMPLEXITY = O(N)
IMPORTANT:
The O(log N) complexity is only guaranteed when
the BST is balanced.
A normal BST is not necessarily balanced.
10. SPACE COMPLEXITY
--------------------------------------------------------
O(H)
WHY?
Because this solution uses recursion.
Every recursive call creates a new function call frame.
Each frame stores information such as:
1. The current root.
2. The target node p.
3. The target node q.
4. Local variables.
These calls remain on the call stack until the recursion
reaches the Lowest Common Ancestor.
CASE 1: BALANCED BST
Height:
H = O(log N)
Recursive stack space:
O(log N)
CASE 2: SKEWED BST
Height:
H = O(N)
Recursive stack space:
O(N)
THEREFORE:
SPACE COMPLEXITY = O(H)
IMPORTANT:
The algorithm does not create another tree or list.
The additional memory comes from recursive calls.
11. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: TWO NODES ON OPPOSITE SIDES
Tree:
      6
     / \
    2   8
p = 2
q = 8
Expected:
6
Reason:
The current root separates both nodes.
EDGE CASE 2: BOTH NODES IN THE LEFT SUBTREE
Tree:
        6
       /
      2
     / \
    0   4
p = 2
q = 4
Expected:
2
Reason:
Both nodes are in the left subtree of 6.
Node 2 is their LCA.
EDGE CASE 3: BOTH NODES IN THE RIGHT SUBTREE
Tree:
    6
     \
      8
     / \
    7   9
p = 7
q = 9
Expected:
8
Reason:
Both nodes are in the right subtree of 6.
Node 8 is their LCA.
EDGE CASE 4: ONE NODE IS AN ANCESTOR OF THE OTHER
Tree:
      6
     /
    2
   /
  0
p = 2
q = 0
Expected:
2
Reason:
Node 2 is an ancestor of node 0.
A node can be its own descendant.
EDGE CASE 5: BOTH TARGETS ARE THE SAME NODE
Tree:
    6
   /
  2
p = 2
q = 2
Expected:
2
Reason:
The node itself is the Lowest Common Ancestor.
EDGE CASE 6: ROOT IS THE LCA
Tree:
       8
      / \
     4   12
p = 4
q = 12
Expected:
8
Reason:
Both nodes are on opposite sides of the root.
EDGE CASE 7: DEEPER COMMON ANCESTOR
Tree:
        8
       /
      4
     / \
    2   6
       / \
      5   7
p = 5
q = 7
Expected:
6
Reason:
Both nodes are descendants of node 6.
EDGE CASE 8: LEFT-SKEWED BST
Tree:
      5
     /
    4
   /
  3
 /
2
p = 2
q = 3
Expected:
3
Reason:
Node 3 is an ancestor of node 2.
EDGE CASE 9: RIGHT-SKEWED BST
Tree:
1
 \
  2
   \
    3
     \
      4
p = 3
q = 4
Expected:
3
Reason:
Node 3 is an ancestor of node 4.
EDGE CASE 10: LCA IS DEEP IN THE TREE
Tree:
        10
       /
      5
     / \
    3   7
       / \
      6   8
p = 6
q = 8
Expected:
7
Reason:
Both nodes are descendants of node 7.
12. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
p = 2
q = 8
Expected = 6
Test 2:
p = 2
q = 4
Expected = 2
Test 3:
p = 3
q = 5
Expected = 4
Test 4:
p = 7
q = 9
Expected = 8
Test 5:
p = 2
q = 0
Expected = 2
Test 6:
p = 2
q = 2
Expected = 2
Test 7:
p = 4
q = 12
Expected = 8
Test 8:
p = 5
q = 7
Expected = 6
Test 9:
p = 3
q = 4
Expected = 3
Test 10:
p = 6
q = 8
Expected = 7
========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand the Lowest Common Ancestor problem.
[ ] I understand what an ancestor means.
[ ] I understand what a Lowest Common Ancestor means.
[ ] I understand that a node can be its own descendant.
[ ] I understand the Binary Search Tree property.
[ ] I understand why smaller values are on the left.
[ ] I understand why greater values are on the right.
[ ] I understand what a TreeNode object represents.
[ ] I understand what root.val means.
[ ] I understand what p.val means.
[ ] I understand what q.val means.
[ ] I understand why we store parentval.
[ ] I understand the Python and operator.
[ ] I understand why we compare both target nodes.
[ ] I understand the first if condition.
[ ] I understand why both greater values lead right.
[ ] I understand root.right.
[ ] I understand recursive function calls.
[ ] I understand why we use self in Python recursion.
[ ] I understand why p and q remain unchanged.
[ ] I understand the second if condition.
[ ] I understand why both smaller values lead left.
[ ] I understand root.left.
[ ] I understand why we use return.
[ ] I understand why the else block returns root.
[ ] I understand how opposite-side nodes identify the LCA.
[ ] I understand how an ancestor can be one of the targets.
[ ] I understand why we do not visit every node.
[ ] I understand the difference between a BST and a normal tree.
[ ] I understand recursive traversal.
[ ] I understand the recursion call stack.
[ ] I understand why time complexity is O(H).
[ ] I understand why balanced BST time is O(log N).
[ ] I understand why skewed BST time is O(N).
[ ] I understand why space complexity is O(H).
[ ] I understand the difference between time and space complexity.
[ ] I can dry-run the algorithm without looking.
[ ] I can convert the original Java code into Python.
[ ] I can write this solution without looking.
========================================================
"""
# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------

# ------------------------------------------------------
# BUILD THE BINARY SEARCH TREE
# ------------------------------------------------------
def insert(root, val):
    # Create a new node when we reach an empty position
    if root is None:
        return TreeNode(val)
    # Insert smaller values into the left subtree
    if val < root.val:
        root.left = insert(root.left, val)
    # Insert greater values into the right subtree
    elif val > root.val:
        root.right = insert(root.right, val)
    # Return the root of the updated tree
    return root
# ------------------------------------------------------
# FIND A NODE BY ITS VALUE
# ------------------------------------------------------
def find_node(root, target):
    # Stop if the current node does not exist
    if root is None:
        return None
    # Return the current node if its value matches
    if root.val == target:
        return root
    # Search the left subtree for smaller values
    if target < root.val:
        return find_node(root.left, target)
    # Search the right subtree for greater values
    return find_node(root.right, target)
# ------------------------------------------------------
# CREATE THE TEST TREE
# ------------------------------------------------------
def build_bst(values):
    root = None
    for value in values:
        root = insert(root, value)
    return root
# ------------------------------------------------------
# RUN THE TEST CASES
# ------------------------------------------------------
solution = Solution()
values = [6, 2, 8, 0, 4, 7, 9, 3, 5]
test_cases = [
    (2, 8, 6),
    (2, 4, 2),
    (3, 5, 4),
    (7, 9, 8),
    (2, 0, 2),
    (2, 2, 2),
    (4, 12, 6),
    (3, 4, 4),
    (5, 7, 6),
    (0, 9, 6)
]
passed = 0
print("LOWEST COMMON ANCESTOR OF A BST - TEST RESULTS")
print("------------------------------------------------")
for p_value, q_value, expected in test_cases:
    # Build a fresh BST for this test
    root = build_bst(values)
    # Find the actual target node objects
    p = find_node(root, p_value)
    q = find_node(root, q_value)
    # Calculate the Lowest Common Ancestor
    result = solution.lowestCommonAncestor(root, p, q)
    # Get the returned node's value
    actual = result.val if result else None
    print("p:", p_value, "| q:", q_value)
    print("Expected:", expected)
    print("Actual:", actual)
    if actual == expected:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("------------------------------------------------")
print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")
