
"""
========================================================
PROBLEM: SUBTREE OF ANOTHER TREE
TOPIC: BINARY TREE + RECURSION
APPROACH: DEPTH-FIRST SEARCH (DFS) + RECURSIVE TREE COMPARISON
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given the roots of two binary trees called root and subRoot:
Return True if subRoot is a subtree of root.
Otherwise, return False.
What is a subtree?
A subtree is a tree that consists of:
1. One node from the original tree.
2. That node and all its descendants.
IMPORTANT:
A subtree must have:
1. The same node values.
2. The same tree structure.
Both conditions must be satisfied.
In simple words:
We need to find whether the second tree exists inside the first tree.
The second tree must match a complete subtree of the first tree.
IMPORTANT:
The entire original tree can also be considered a subtree of itself.
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
root = [3, 4, 5, 1, 2]
subRoot = [4, 1, 2]
Output:
True
Explanation:
The original tree:
          3
         / \
        4   5
       / \
      1   2
The second tree:
        4
       / \
      1   2
The subtree rooted at node 4 has:
1. The same root value: 4.
2. The same left child: 1.
3. The same right child: 2.
4. The same structure.
Therefore:
subRoot is a subtree of root.
Result = True
Example 2:
Input:
root = [3, 4, 5, 1, 2, None, None, None, None, 0]
subRoot = [4, 1, 2]
Output:
False
Explanation:
The original tree:
          3
         / \
        4   5
       / \
      1   2
     /
    0
The second tree:
        4
       / \
      1   2
The root values match.
The left and right child values also match.
However:
The first tree has an additional left child 0 under node 1.
The second tree does not have this child.
The structures are different.
Therefore:
subRoot is NOT a subtree of root.
Result = False
IMPORTANT:
Matching node values alone is not enough.
The complete structure must also match.
3. MY APPROACH: DFS + RECURSIVE TREE COMPARISON
--------------------------------------------------------
I use two recursive functions:
1. isSame()
2. isSubtree()
FUNCTION 1: isSame()
Purpose:
Checks whether two binary trees are exactly identical.
It compares:
1. Their root values.
2. Their left subtrees.
3. Their right subtrees.
4. Their complete structures.
It returns:
True if both trees are identical.
False if they are different.
FUNCTION 2: isSubtree()
Purpose:
Searches for subRoot inside the original root tree.
It visits each node of the original tree.
At every node:
1. It calls isSame().
2. It checks whether the current subtree matches subRoot.
3. If they match, it returns True.
4. Otherwise, it searches the left subtree.
5. Then it searches the right subtree.
MY STEPS:
1. Define a recursive function called isSame().
2. Check whether both nodes are None.
3. If both are None, return True.
4. If only one node is None, return False.
5. Compare the values of both nodes.
6. If the values are different, return False.
7. Recursively compare their left children.
8. Recursively compare their right children.
9. Define another recursive function called isSubtree().
10. Check whether root is None.
11. If root is None, return False.
12. Compare the current subtree with subRoot using isSame().
13. If they are identical, return True.
14. Otherwise, recursively search the left subtree.
15. Recursively search the right subtree.
16. Return the result of the recursive search.
WHY DO WE NEED TWO FUNCTIONS?
isSame():
Checks whether two trees are identical.
isSubtree():
Searches for a matching tree inside another tree.
These functions solve two different problems.
isSame() answers:
"Are these two trees exactly the same?"
isSubtree() answers:
"Does this tree contain the other tree?"
4. PYTHON SOLUTION
--------------------------------------------------------
"""
from typing import Optional
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        # Store the value of the current node
        self.val = val
        # Store the reference to the left child
        self.left = left
        # Store the reference to the right child
        self.right = right
class Solution:
    def isSame(self, s: Optional[TreeNode], t: Optional[TreeNode]) -> bool:
        # If both nodes are None, their structures match
        if s is None and t is None:
            return True
        # If only one node is None, the structures are different
        if s is None or t is None:
            return False
        # If the node values are different, the trees are not identical
        if s.val != t.val:
            return False
        # Compare both left subtrees and both right subtrees
        return self.isSame(s.left, t.left) and self.isSame(s.right, t.right)
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # If the original tree is empty, it cannot contain a non-empty subtree
        if root is None:
            return False
        # Check whether the current subtree is identical to subRoot
        if self.isSame(root, subRoot):
            return True
        # Search the left subtree or the right subtree
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
"""
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
class TreeNode:
Creates a class called TreeNode.
A binary tree consists of nodes.
Each node contains:
1. A value.
2. A reference to its left child.
3. A reference to its right child.
def __init__(self, val=0, left=None, right=None):
This is the constructor of the TreeNode class.
It runs when we create a new tree node.
self:
Refers to the current node object.
val:
The value stored inside the node.
left:
The reference to the left child.
right:
The reference to the right child.
self.val = val
Stores the node's value.
self.left = left
Stores the reference to the left child.
self.right = right
Stores the reference to the right child.
Example:
root = TreeNode(3)
This creates:
       3
Both children are None because we did not provide them.
A. UNDERSTANDING THE SOLUTION CLASS
--------------------------------------------------------
class Solution:
Creates a class called Solution.
LeetCode commonly uses this class structure.
Inside this class, we define two recursive functions:
1. isSame()
2. isSubtree()
B. UNDERSTANDING THE isSame() FUNCTION
--------------------------------------------------------
def isSame(self, s: Optional[TreeNode], t: Optional[TreeNode]) -> bool:
Creates a function called isSame.
Its responsibility:
Check whether two binary trees are identical.
Parameters:
self:
Refers to the current Solution object.
s:
The root of the first tree being compared.
t:
The root of the second tree being compared.
Optional[TreeNode]:
Means the variable can contain:
1. A TreeNode object.
2. None.
Why do we use Optional?
Because a binary tree can have missing children.
For example:
        4
       /
      2
The right child of node 4 is None.
-> bool:
Means the function returns a Boolean value.
A Boolean has two possible values:
True
False
C. BASE CASE 1: BOTH NODES ARE NONE
--------------------------------------------------------
if s is None and t is None:
    return True
THIS IS THE FIRST IMPORTANT CONDITION.
Let's understand it.
PART 1:
s is None
Checks whether the first node does not exist.
PART 2:
t is None
Checks whether the second node does not exist.
PART 3:
and
Both conditions must be True.
Therefore:
Both nodes must be None.
Why do we return True?
Because both trees have the same structure at this position.
Example:
Tree 1:
       4
      /
     2
Tree 2:
       4
      /
     2
When comparing the right children of node 4:
s = None
t = None
Both children are missing.
They match.
Therefore:
return True
IMPORTANT:
Two missing children are identical.
D. BASE CASE 2: ONLY ONE NODE IS NONE
--------------------------------------------------------
if s is None or t is None:
    return False
THIS IS THE SECOND IMPORTANT CONDITION.
Let's understand it.
PART 1:
s is None
Checks whether the first node is missing.
PART 2:
t is None
Checks whether the second node is missing.
PART 3:
or
At least one condition must be True.
Therefore:
One node is missing, or both are not None.
However, the previous condition already handled the situation where both are None.
So this condition means:
Exactly one node is None.
Why do we return False?
Because the tree structures are different.
Example 1:
Tree 1:
       4
      /
     2
Tree 2:
       4
        \
         2
When comparing the left children:
s = TreeNode(2)
t = None
One node exists.
The other does not.
Therefore:
return False
Example 2:
Tree 1:
       4
Tree 2:
       4
      /
     2
When comparing their left children:
s = None
t = TreeNode(2)
The structures are different.
Therefore:
return False
IMPORTANT:
A missing node in one tree cannot match an existing node in the other tree.
WHY DO WE CHECK BOTH NONE BEFORE CHECKING ONE NONE?
Consider:
s = None
t = None
The first condition returns True.
If we only used:
if s is None or t is None:
    return False
We would incorrectly return False.
Therefore:
The order of the two conditions is important.
E. COMPARE THE NODE VALUES
--------------------------------------------------------
if s.val != t.val:
    return False
This condition checks whether the values of the current nodes are different.
PART 1:
s.val
Gets the value of the first node.
PART 2:
t.val
Gets the value of the second node.
PART 3:
!=
Means NOT EQUAL.
Example:
s.val = 4
t.val = 5
Comparison:
4 != 5
Result:
True
Therefore:
return False
The two trees cannot be identical.
Another example:
s.val = 4
t.val = 4
Comparison:
4 != 4
Result:
False
The values match.
We continue comparing their children.
IMPORTANT:
We only access .val after checking that neither node is None.
This prevents accessing an attribute of a missing node.
F. RECURSIVELY COMPARE THE LEFT AND RIGHT SUBTREES
--------------------------------------------------------
return self.isSame(s.left, t.left) and self.isSame(s.right, t.right)
THIS IS THE MOST IMPORTANT LINE IN THE isSame() FUNCTION.
It performs two recursive comparisons.
PART 1:
self.isSame(s.left, t.left)
Compares the left children of both trees.
It checks whether their left subtrees are identical.
PART 2:
self.isSame(s.right, t.right)
Compares the right children of both trees.
It checks whether their right subtrees are identical.
PART 3:
and
Both recursive comparisons must return True.
Why?
Because two binary trees are identical only when:
1. Their root values match.
2. Their left subtrees match.
3. Their right subtrees match.
Example:
Tree 1:
        4
       / \
      2   7
Tree 2:
        4
       / \
      2   7
Comparison:
Root:
4 == 4
Left:
2 == 2
Right:
7 == 7
Both structures match.
Result:
True
Another example:
Tree 1:
        4
       / \
      2   7
Tree 2:
        4
       / \
      2   8
Comparison:
Root:
4 == 4
Left:
2 == 2
Right:
7 != 8
Result:
False
WHY DO WE USE and INSTEAD OF or?
Because both sides must match.
If the left subtree matches but the right subtree does not:
The complete trees are not identical.
Therefore:
We use and.
IMPORTANT:
Python evaluates the right side of and only if the left side is True.
This is called short-circuit evaluation.
If the left subtree is different:
There is no need to compare the right subtree.
G. UNDERSTANDING THE isSubtree() FUNCTION
--------------------------------------------------------
def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
Creates another recursive function called isSubtree.
Its responsibility:
Find whether subRoot exists inside root.
Parameters:
self:
Refers to the current Solution object.
root:
The current node of the original tree.
subRoot:
The root of the tree we are searching for.
Optional[TreeNode]:
Either a TreeNode object or None.
-> bool:
The function returns True or False.
IMPORTANT:
The root parameter changes during recursion.
Initially:
root = original tree root
Later:
root = root.left
Or:
root = root.right
This allows us to search the entire original tree.
H. BASE CASE: ORIGINAL TREE IS EMPTY
--------------------------------------------------------
if root is None:
    return False
Checks whether the current node of the original tree is missing.
Why do we return False?
Because there is no node at this position that can serve as the root of a non-empty subRoot.
Example:
Original tree:
       3
      /
     4
Search reaches:
root = None
There is no node to compare.
Therefore:
return False
IMPORTANT:
This implementation follows the supplied Java code and assumes subRoot is non-empty, as in the usual LeetCode problem constraints.
I. CHECK WHETHER THE CURRENT SUBTREE MATCHES
--------------------------------------------------------
if self.isSame(root, subRoot):
    return True
THIS IS THE MOST IMPORTANT LINE IN THE isSubtree() FUNCTION.
Let's understand it.
self.isSame(root, subRoot)
Calls the first recursive function.
It compares:
1. The subtree starting at the current root node.
2. The entire subRoot tree.
There are two possible results.
CASE 1:
isSame() returns True.
The current subtree matches subRoot completely.
Therefore:
return True
We have found the required subtree.
CASE 2:
isSame() returns False.
The current subtree does not match.
We need to search other nodes.
Example:
Original tree:
          3
         / \
        4   5
       / \
      1   2
Search tree:
        4
       / \
      1   2
First comparison:
isSame(node 3, node 4)
The values are different.
Result:
False
We cannot stop searching.
We need to explore the children of node 3.
J. SEARCH THE LEFT AND RIGHT SUBTREES
--------------------------------------------------------
return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
THIS IS THE SECOND MOST IMPORTANT LINE IN THE isSubtree() FUNCTION.
It performs two recursive searches.
PART 1:
self.isSubtree(root.left, subRoot)
Searches for subRoot inside the left subtree.
PART 2:
self.isSubtree(root.right, subRoot)
Searches for subRoot inside the right subtree.
PART 3:
or
We only need one successful match.
If the left subtree contains subRoot:
Return True.
Otherwise:
Search the right subtree.
WHY DO WE USE or INSTEAD OF and?
Because the subtree only needs to exist in one location.
It does not need to exist in both the left and right subtrees.
Example:
          3
         / \
        4   5
       / \
      1   2
subRoot:
        4
       / \
      1   2
The left subtree contains the required tree.
The right subtree does not.
However:
The answer is still True.
Therefore:
We use or.
IMPORTANT:
Python also uses short-circuit evaluation with or.
If the left recursive search returns True:
Python does not execute the right recursive search.
The answer is already known.
K. UNDERSTANDING THE DIFFERENCE BETWEEN THE TWO FUNCTIONS
--------------------------------------------------------
FUNCTION 1: isSame()
Purpose:
Compare two trees.
Question:
Are these two trees identical?
Example:
Tree 1:
       4
      /
     2
Tree 2:
       4
      /
     2
Result:
True
FUNCTION 2: isSubtree()
Purpose:
Search for one tree inside another tree.
Question:
Does the original tree contain the second tree?
Example:
Original tree:
          3
         / \
        4   5
       / \
      1   2
Search tree:
        4
       / \
      1   2
Result:
True
IMPORTANT:
isSubtree() repeatedly calls isSame().
isSame() checks one possible location.
isSubtree() searches all possible locations.
6. COMPLETE DRY RUN
--------------------------------------------------------
Input:
root:
          3
         / \
        4   5
       / \
      1   2
subRoot:
        4
       / \
      1   2
INITIAL STATE:
root = TreeNode(3)
subRoot = TreeNode(4)
We start:
isSubtree(root, subRoot)
STEP 1: CHECK NODE 3
--------------------------------------------------------
Current node:
root.val = 3
subRoot.val = 4
Execute:
if root is None:
root is not None.
Condition:
False
Continue.
Execute:
isSame(root, subRoot)
Compare:
3 != 4
Therefore:
isSame() returns False.
Node 3 is not the root of the required subtree.
Now execute:
isSubtree(root.left, subRoot) or isSubtree(root.right, subRoot)
We start searching the left subtree.
STEP 2: CHECK NODE 4
--------------------------------------------------------
Current node:
root = TreeNode(4)
subRoot = TreeNode(4)
Execute:
isSame(root, subRoot)
Compare root values:
4 == 4
The values match.
Now compare the left children.
isSame(node 1, node 1)
Compare:
1 == 1
The values match.
Compare their left children:
None and None
Result:
True
Compare their right children:
None and None
Result:
True
Therefore:
isSame(node 1, node 1) returns True.
Now compare the right children of node 4.
isSame(node 2, node 2)
Compare:
2 == 2
The values match.
Compare their left children:
None and None
Result:
True
Compare their right children:
None and None
Result:
True
Therefore:
isSame(node 2, node 2) returns True.
Now evaluate:
isSame(left children) and isSame(right children)
True and True
Result:
True
The root values also match.
Therefore:
isSame(node 4, node 4) returns True.
Return to isSubtree():
if self.isSame(root, subRoot):
The condition is True.
Execute:
return True
FINAL RESULT:
True
IMPORTANT:
We do not need to search the right subtree.
The required subtree has already been found.
7. RECURSIVE CALL FLOW
--------------------------------------------------------
Let's understand how the functions work together.
Initial function call:
isSubtree(node 3, subRoot 4)
|
|-- isSame(node 3, subRoot 4)
|   |
|   |-- 3 != 4
|   |
|   |-- Returns False
|
|-- Search left subtree
    |
    |-- isSubtree(node 4, subRoot 4)
        |
        |-- isSame(node 4, subRoot 4)
        |   |
        |   |-- Compare root values: 4 == 4
        |   |
        |   |-- Compare left subtrees
        |   |   |
        |   |   |-- isSame(node 1, node 1)
        |   |       |
        |   |       |-- Compare values
        |   |       |-- Compare missing children
        |   |       |-- Returns True
        |   |
        |   |-- Compare right subtrees
        |       |
        |       |-- isSame(node 2, node 2)
        |           |
        |           |-- Compare values
        |           |-- Compare missing children
        |           |-- Returns True
        |
        |-- Both subtrees match
        |
        |-- Returns True
|
FINAL RESULT:
True
IMPORTANT:
There are two different recursion processes.
1. isSubtree() searches different starting nodes.
2. isSame() compares the complete trees from a particular starting node.
8. WHY THIS APPROACH WORKS
--------------------------------------------------------
The algorithm checks every possible node in the original tree.
Each node can potentially be the root of subRoot.
For every possible starting node:
We use isSame() to check whether the entire subtree matches.
isSame() checks:
1. Node values.
2. Left child structure.
3. Right child structure.
4. Missing children.
Therefore:
It cannot accept trees that only have matching values but different structures.
The algorithm returns True when at least one complete match is found.
Otherwise:
It returns False after searching all possible locations.
9. TIME COMPLEXITY
--------------------------------------------------------
O(N * M)
Where:
N = Number of nodes in the original tree.
M = Number of nodes in subRoot.
There are two recursive functions.
1. OUTER SEARCH: isSubtree()
--------------------------------------------------------
The function:
isSubtree(root, subRoot)
Visits nodes in the original tree.
In the worst case:
It may visit all N nodes.
Therefore:
Outer traversal = O(N)
2. INNER COMPARISON: isSame()
--------------------------------------------------------
At every possible starting node:
We may compare the current subtree with subRoot.
In the worst case:
isSame() may visit all M nodes.
Therefore:
One tree comparison = O(M)
3. TOTAL TIME COMPLEXITY
--------------------------------------------------------
The outer function may perform up to N comparisons.
Each comparison may take O(M).
Therefore:
O(N) * O(M)
TIME COMPLEXITY = O(N * M)
IMPORTANT:
Why is it not simply O(N)?
Because we do not only visit each node once.
At every possible starting node:
We may compare an entire subtree again.
This creates repeated work.
Example:
Original tree contains 1,000 nodes.
subRoot contains 100 nodes.
In a worst-case situation:
The algorithm may perform up to 1,000 comparisons.
Each comparison may inspect up to 100 nodes.
Therefore:
The upper-bound work is proportional to:
1,000 * 100
TIME COMPLEXITY = O(N * M)
10. SPACE COMPLEXITY
--------------------------------------------------------
O(H + K)
Where:
H = Height of the original tree.
K = Height of subRoot.
Why?
Because both functions use recursion.
There are two recursion processes.
1. OUTER RECURSION: isSubtree()
--------------------------------------------------------
The function searches the original tree.
Its recursive calls follow a path through the tree.
The maximum recursion depth depends on the height of root.
Therefore:
Outer recursion space = O(H)
2. INNER RECURSION: isSame()
--------------------------------------------------------
The function compares two trees.
It recursively follows their left and right children.
Its maximum recursion depth depends on the height of subRoot.
Therefore:
Inner recursion space = O(K)
3. TOTAL SPACE COMPLEXITY
--------------------------------------------------------
Outer recursion = O(H)
Inner recursion = O(K)
Therefore:
SPACE COMPLEXITY = O(H + K)
WORST-CASE SPACE:
If both trees are completely skewed:
H = N
K = M
Therefore:
SPACE COMPLEXITY = O(N + M)
BALANCED TREES:
If both trees are balanced:
Their recursion heights are approximately logarithmic.
Therefore:
SPACE COMPLEXITY = O(log N + log M)
IMPORTANT:
We are not creating another list or array containing all tree nodes.
The additional memory mainly comes from the recursive call stack.
11. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: ORIGINAL TREE CONTAINS ONLY ONE NODE
Input:
root:
    5
subRoot:
    5
Expected:
True
Reason:
Both trees contain one node.
Their values match.
Their structures match.
EDGE CASE 2: DIFFERENT ROOT VALUES
Input:
root:
    3
subRoot:
    4
Expected:
False
Reason:
3 != 4
The trees are not identical.
There are no other nodes to search.
EDGE CASE 3: SUBTREE EXISTS ON THE LEFT
Input:
root:
        3
       /
      4
     / \
    1   2
subRoot:
      4
     / \
    1   2
Expected:
True
Reason:
The left subtree matches subRoot completely.
EDGE CASE 4: SUBTREE EXISTS ON THE RIGHT
Input:
root:
        3
       / \
      4   5
         / \
        1   2
subRoot:
        5
       / \
      1   2
Expected:
True
Reason:
The right subtree matches subRoot completely.
EDGE CASE 5: DIFFERENT NODE VALUES
Input:
root:
        3
       / \
      4   5
     / \
    1   2
subRoot:
        4
       / \
      1   9
Expected:
False
Reason:
The right child values are different.
2 != 9
EDGE CASE 6: SAME VALUES BUT DIFFERENT STRUCTURE
Input:
root:
        4
       /
      2
subRoot:
        4
         \
          2
Expected:
False
Reason:
The first tree has a left child.
The second tree has a right child.
Their structures are different.
EDGE CASE 7: ADDITIONAL DESCENDANT
Input:
root:
        4
       / \
      1   2
     /
    0
subRoot:
        4
       / \
      1   2
Expected:
False
Reason:
The subtree rooted at node 4 contains an additional descendant.
The structures do not match.
EDGE CASE 8: ORIGINAL TREE IS EMPTY
Input:
root = None
subRoot:
    4
Expected:
False
Reason:
There is no original tree to search.
EDGE CASE 9: SUBTREE IS NOT FOUND
Input:
root:
        3
       / \
      4   5
subRoot:
        8
       / \
      9   10
Expected:
False
Reason:
No node in the original tree produces an identical subtree.
EDGE CASE 10: ENTIRE TREE IS THE SUBTREE
Input:
root:
        4
       / \
      2   7
subRoot:
        4
       / \
      2   7
Expected:
True
Reason:
The two complete trees are identical.
IMPORTANT:
The supplied Java implementation returns False when subRoot is None.
This Python translation preserves that behavior.
The usual LeetCode constraints use a non-empty subRoot.
12. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Input:
root = [3, 4, 5, 1, 2]
subRoot = [4, 1, 2]
Expected:
True
Test 2:
Input:
root = [3, 4, 5, 1, 2, None, None, None, None, 0]
subRoot = [4, 1, 2]
Expected:
False
Test 3:
Input:
root = [5]
subRoot = [5]
Expected:
True
Test 4:
Input:
root = [3]
subRoot = [4]
Expected:
False
Test 5:
Input:
root = [3, 4, 5, 1, 2]
subRoot = [5]
Expected:
True
Test 6:
Input:
root = [3, 4, 5, 1, 2]
subRoot = [8]
Expected:
False
Test 7:
Input:
root = [4, 2, 7]
subRoot = [4, 2, 7]
Expected:
True
Test 8:
Input:
root = [4, 2, 7]
subRoot = [4, None, 2]
Expected:
False
Test 9:
Input:
root = [3, 4, 5]
subRoot = [5]
Expected:
True
Test 10:
Input:
root = [3, 4, 5]
subRoot = [8, 9, 10]
Expected:
False
========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand the Subtree of Another Tree problem.
[ ] I understand what a binary tree is.
[ ] I understand what a subtree is.
[ ] I understand that a subtree includes all descendants.
[ ] I understand why both values and structures must match.
[ ] I understand why we need two recursive functions.
[ ] I understand the responsibility of isSame().
[ ] I understand the responsibility of isSubtree().
[ ] I understand what a TreeNode object represents.
[ ] I understand the TreeNode constructor.
[ ] I understand self.val.
[ ] I understand self.left.
[ ] I understand self.right.
[ ] I understand Optional[TreeNode].
[ ] I understand the Python return type -> bool.
[ ] I understand why both None nodes return True.
[ ] I understand why only one None node returns False.
[ ] I understand why we check None before accessing .val.
[ ] I understand how s.val and t.val work.
[ ] I understand the != operator.
[ ] I understand how recursive left subtree comparison works.
[ ] I understand how recursive right subtree comparison works.
[ ] I understand why we use and in isSame().
[ ] I understand short-circuit evaluation with and.
[ ] I understand why root is None returns False.
[ ] I understand how isSame(root, subRoot) works.
[ ] I understand why isSubtree() calls isSame().
[ ] I understand why we search the left subtree.
[ ] I understand why we search the right subtree.
[ ] I understand why we use or in isSubtree().
[ ] I understand short-circuit evaluation with or.
[ ] I understand the difference between and and or.
[ ] I understand how recursion moves through a binary tree.
[ ] I understand the recursive call flow.
[ ] I can perform the complete dry run.
[ ] I understand why matching values alone is insufficient.
[ ] I understand how missing children affect tree structure.
[ ] I understand why time complexity is O(N * M).
[ ] I understand why space complexity is O(H + K).
[ ] I understand recursive call stack memory.
[ ] I understand the edge cases.
[ ] I can write the isSame() function without looking.
[ ] I can write the isSubtree() function without looking.
[ ] I can solve this problem without looking at the solution.
========================================================
"""
# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------
from collections import deque
def build_tree(values):
    # Return None if the input list is empty or the root is None
    if not values or values[0] is None:
        return None
    # Create the root node
    root = TreeNode(values[0])
    # Create a queue to process nodes level by level
    queue = deque([root])
    # Track the current position in the input list
    i = 1
    # Continue while there are nodes to process and values to assign
    while queue and i < len(values):
        # Remove the next parent node from the queue
        current = queue.popleft()
        # Assign its left child if a value is available
        if i < len(values) and values[i] is not None:
            current.left = TreeNode(values[i])
            queue.append(current.left)
        # Move to the next input value
        i += 1
        # Assign its right child if a value is available
        if i < len(values) and values[i] is not None:
            current.right = TreeNode(values[i])
            queue.append(current.right)
        # Move to the next input value
        i += 1
    # Return the completed binary tree
    return root
solution = Solution()
test_cases = [
    ([3, 4, 5, 1, 2], [4, 1, 2], True),
    ([3, 4, 5, 1, 2, None, None, None, None, 0], [4, 1, 2], False),
    ([5], [5], True),
    ([3], [4], False),
    ([3, 4, 5, 1, 2], [5], True),
    ([3, 4, 5, 1, 2], [8], False),
    ([4, 2, 7], [4, 2, 7], True),
    ([4, 2, 7], [4, None, 2], False),
    ([3, 4, 5], [5], True),
    ([3, 4, 5], [8, 9, 10], False)
]
passed = 0
print("SUBTREE OF ANOTHER TREE - TEST RESULTS")
print("----------------------------------------------")
for root_values, subRoot_values, expected in test_cases:
    # Convert the input lists into binary trees
    root = build_tree(root_values)
    subRoot = build_tree(subRoot_values)
    # Execute the solution
    result = solution.isSubtree(root, subRoot)
    # Display the test information
    print("Root:", root_values)
    print("SubRoot:", subRoot_values)
    print("Expected:", expected)
    print("Actual:", result)
    # Check whether the result matches the expected answer
    if result == expected:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("----------------------------------------------")
print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")
