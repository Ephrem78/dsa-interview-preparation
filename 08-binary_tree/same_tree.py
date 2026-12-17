
"""
========================================================
PROBLEM: SAME TREE
TOPIC: BINARY TREE + RECURSION
APPROACH: DEPTH-FIRST SEARCH (DFS) + RECURSIVE COMPARISON
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given the roots of two binary trees called p and q:
Write a function to check whether the two trees are the same.
Two binary trees are considered the same if:
1. They have the same structure.
2. Their corresponding nodes have the same values.
In simple words:
We need to compare two binary trees.
Every node in the first tree must have a matching node in the second tree.
The matching nodes must also contain the same values.
IMPORTANT:
Having the same values is NOT enough.
The structure must also be identical.
For example:
Tree 1:
       1
      / \
     2   3
Tree 2:
       1
      / \
     2   3
These trees are the same.
However:
Tree 1:
       1
      /
     2
Tree 2:
       1
        \
         2
These trees are NOT the same.
Why?
The first tree has a left child.
The second tree has a right child.
Their structures are different.
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
p = [1, 2, 3]
q = [1, 2, 3]
Output:
True
Explanation:
Compare the root nodes:
p.val = 1
q.val = 1
They are equal.
Compare the left children:
p.left.val = 2
q.left.val = 2
They are equal.
Compare the right children:
p.right.val = 3
q.right.val = 3
They are equal.
Both trees have the same structure.
Therefore:
Output = True
Example 2:
Input:
p = [1, 2]
q = [1, None, 2]
Output:
False
Explanation:
Compare the root nodes:
p.val = 1
q.val = 1
They are equal.
Now compare their left children:
p.left.val = 2
q.left = None
One node exists, but the other does not.
Therefore:
The structures are different.
Output = False
Example 3:
Input:
p = [1, 2, 1]
q = [1, 1, 2]
Output:
False
Explanation:
The root nodes are equal:
1 == 1
The left children are different:
2 != 1
Therefore:
Output = False
3. MY APPROACH: RECURSION + DEPTH-FIRST SEARCH
--------------------------------------------------------
I use one main technique:
1. RECURSION
Recursion means a function calls itself to solve a smaller version of the same problem.
In this problem:
We compare the current nodes of both trees.
Then we recursively compare:
1. The left subtree of p with the left subtree of q.
2. The right subtree of p with the right subtree of q.
We continue until we find a difference or reach the end of both trees.
MY STEPS:
1. Receive the roots of two binary trees: p and q.
2. Check whether both nodes are None.
3. If both are None, return True.
4. Check whether only one node is None.
5. If only one is None, return False.
6. Compare the values of the current nodes.
7. If their values are different, return False.
8. Recursively compare the left children.
9. Recursively compare the right children.
10. Return True only if BOTH recursive comparisons return True.
IMPORTANT:
We must compare corresponding positions.
Left child of p must be compared with left child of q.
Right child of p must be compared with right child of q.
We must not compare the left child of one tree with the right child of the other tree.
4. PYTHON SOLUTION
--------------------------------------------------------
"""
from typing import Optional
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # If both nodes are empty, they are the same
        if p is None and q is None:
            return True
        # If only one node is empty, the structures are different
        if p is None or q is None:
            return False
        # If the current node values are different, the trees are different
        if p.val != q.val:
            return False
        # Compare both left subtrees and both right subtrees
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
"""
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
class TreeNode:
Creates a class representing one node in a binary tree.
A binary tree node contains three important parts:
1. val: The value stored inside the node.
2. left: A reference to the left child.
3. right: A reference to the right child.
Example:
node = TreeNode(1)
This creates a node containing:
val = 1
left = None
right = None
IMPORTANT:
LeetCode provides the TreeNode class automatically.
We define it here only because we want to run the solution independently in VS Code.
class Solution:
Creates a class called Solution.
LeetCode commonly uses this class structure.
def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
Creates a function called isSameTree.
Its responsibility is to compare two binary trees.
self:
Refers to the current object of the Solution class.
p:
Represents the current node in the first binary tree.
q:
Represents the current node in the second binary tree.
Optional[TreeNode]:
Means that the variable can contain:
1. A TreeNode object.
2. None.
Why is None possible?
Because binary trees can have missing children.
Example:
p.left = None
q.right = None
-> bool:
Means the function returns a Boolean value.
A Boolean has only two possible values:
True
False
A. CHECK WHETHER BOTH NODES ARE EMPTY
--------------------------------------------------------
if p is None and q is None:
    return True
THIS IS THE FIRST IMPORTANT CONDITION.
Let's understand each part.
PART 1:
p is None
Checks whether the current node in the first tree does not exist.
PART 2:
q is None
Checks whether the current node in the second tree does not exist.
PART 3:
and
The and operator requires BOTH conditions to be True.
Therefore:
p is None AND q is None
means both nodes are empty.
Why should we return True?
Because both trees have the same structure at this position.
Neither tree has a node here.
Example:
Tree 1:
    1
   /
  2
Tree 2:
    1
   /
  2
When we compare the missing right children:
p.right = None
q.right = None
Both are empty.
Therefore:
return True
IMPORTANT:
Two missing nodes match each other.
They do not represent a structural difference.
B. CHECK WHETHER ONLY ONE NODE IS EMPTY
--------------------------------------------------------
if p is None or q is None:
    return False
THIS IS THE SECOND IMPORTANT CONDITION.
Let's understand each part.
PART 1:
p is None
Checks whether the first node is missing.
PART 2:
q is None
Checks whether the second node is missing.
PART 3:
or
The or operator requires at least ONE condition to be True.
Therefore:
p is None OR q is None
means at least one node is missing.
Because the previous condition already handled the situation where BOTH nodes are None, this condition means:
Exactly one node is None.
Why should we return False?
Because the two trees have different structures.
Example:
Tree 1:
    1
   /
  2
Tree 2:
    1
     \
      2
Compare the left children:
p.left = TreeNode(2)
q.left = None
Therefore:
p is None = False
q is None = True
The or condition becomes:
False or True
Result:
True
Therefore:
return False
IMPORTANT:
One existing node cannot match a missing node.
C. COMPARE THE CURRENT NODE VALUES
--------------------------------------------------------
if p.val != q.val:
    return False
At this point:
We already know that neither p nor q is None.
Therefore:
We can safely access their values.
p.val:
Gets the value of the current node in the first tree.
q.val:
Gets the value of the current node in the second tree.
!=:
Means NOT EQUAL.
Example:
p.val = 5
q.val = 5
Comparison:
5 != 5
Result:
False
The values are equal.
We continue.
Another example:
p.val = 5
q.val = 8
Comparison:
5 != 8
Result:
True
The values are different.
Therefore:
return False
IMPORTANT:
We do not need to compare the remaining children if the current node values are already different.
The entire trees cannot be identical.
D. RECURSIVELY COMPARE THE LEFT AND RIGHT SUBTREES
--------------------------------------------------------
return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
THIS IS THE MOST IMPORTANT LINE IN THE RECURSIVE ALGORITHM.
It contains:
1. A recursive function call for the left subtree.
2. A recursive function call for the right subtree.
3. The Boolean AND operator.
Let's understand each part.
PART 1:
self.isSameTree(p.left, q.left)
Calls the same function again.
However, this time:
p.left = Left child of the first tree.
q.left = Left child of the second tree.
We compare their left subtrees.
Example:
Tree 1:
       1
      /
     2
Tree 2:
       1
      /
     2
The function compares:
isSameTree(2, 2)
It checks the values and continues comparing their children.
PART 2:
self.isSameTree(p.right, q.right)
Calls the same function again.
This time:
p.right = Right child of the first tree.
q.right = Right child of the second tree.
We compare their right subtrees.
Example:
Tree 1:
       1
        \
         3
Tree 2:
       1
        \
         3
The function compares:
isSameTree(3, 3)
PART 3:
and
Requires both recursive comparisons to return True.
Example 1:
Left subtree comparison = True
Right subtree comparison = True
Result:
True and True
Output:
True
Example 2:
Left subtree comparison = False
Right subtree comparison = True
Result:
False and True
Output:
False
Example 3:
Left subtree comparison = True
Right subtree comparison = False
Result:
True and False
Output:
False
IMPORTANT:
Both subtrees must be identical.
If either subtree is different, the complete trees are different.
WHY DO WE USE RECURSION?
Because every subtree is itself a binary tree.
We can solve the smaller problem using the same function.
Instead of writing separate comparison logic for every level:
We call isSameTree() again.
The function continues until it reaches:
1. Two empty nodes.
2. One empty node.
3. Two nodes with different values.
These are our stopping conditions.
E. UNDERSTANDING THE RECURSION STOPPING CONDITIONS
--------------------------------------------------------
Recursion needs a stopping condition.
Otherwise, the function could continue calling itself without reaching an answer.
Our algorithm has three important stopping conditions.
STOPPING CONDITION 1:
if p is None and q is None:
    return True
Both nodes are missing.
They match.
STOPPING CONDITION 2:
if p is None or q is None:
    return False
Only one node is missing.
The structures are different.
STOPPING CONDITION 3:
if p.val != q.val:
    return False
Both nodes exist, but their values are different.
The trees are different.
When none of these conditions stops execution:
The algorithm recursively compares the children.
6. COMPLETE DRY RUN
--------------------------------------------------------
Input:
p = [1, 2, 3]
q = [1, 2, 3]
TREE STRUCTURE:
Tree p:
       1
      / \
     2   3
Tree q:
       1
      / \
     2   3
INITIAL FUNCTION CALL:
isSameTree(p, q)
CURRENT NODES:
p.val = 1
q.val = 1
STEP 1: CHECK WHETHER BOTH NODES ARE NONE
--------------------------------------------------------
if p is None and q is None:
p is None = False
q is None = False
Comparison:
False and False
Result:
False
Continue.
STEP 2: CHECK WHETHER ONE NODE IS NONE
--------------------------------------------------------
if p is None or q is None:
p is None = False
q is None = False
Comparison:
False or False
Result:
False
Continue.
STEP 3: COMPARE THE NODE VALUES
--------------------------------------------------------
if p.val != q.val:
p.val = 1
q.val = 1
Comparison:
1 != 1
Result:
False
The values are equal.
Continue.
STEP 4: RECURSIVELY COMPARE THE LEFT AND RIGHT SUBTREES
--------------------------------------------------------
return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
We first examine the left subtree.
RECURSIVE CALL 1:
isSameTree(p.left, q.left)
CURRENT NODES:
p.left.val = 2
q.left.val = 2
Check whether both are None:
False
Check whether one is None:
False
Compare values:
2 != 2
Result:
False
Continue.
Compare their children.
RECURSIVE CALL 2:
isSameTree(p.left.left, q.left.left)
CURRENT NODES:
None and None
Check:
p is None and q is None
Result:
True
Return True.
RECURSIVE CALL 3:
isSameTree(p.left.right, q.left.right)
CURRENT NODES:
None and None
Check:
p is None and q is None
Result:
True
Return True.
LEFT SUBTREE RESULT:
True and True
Result:
True
Now examine the right subtree of the original root.
RECURSIVE CALL 4:
isSameTree(p.right, q.right)
CURRENT NODES:
p.right.val = 3
q.right.val = 3
Check whether both are None:
False
Check whether one is None:
False
Compare values:
3 != 3
Result:
False
Continue.
Compare their children.
RECURSIVE CALL 5:
isSameTree(p.right.left, q.right.left)
CURRENT NODES:
None and None
Result:
True
RECURSIVE CALL 6:
isSameTree(p.right.right, q.right.right)
CURRENT NODES:
None and None
Result:
True
RIGHT SUBTREE RESULT:
True and True
Result:
True
FINAL COMPARISON:
Left subtree result = True
Right subtree result = True
Combine:
True and True
Result:
True
FINAL OUTPUT:
True
THE TWO TREES ARE IDENTICAL.
7. COMPLETE DRY RUN: DIFFERENT TREE STRUCTURES
--------------------------------------------------------
Input:
p = [1, 2]
q = [1, None, 2]
TREE STRUCTURE:
Tree p:
       1
      /
     2
Tree q:
       1
        \
         2
INITIAL FUNCTION CALL:
isSameTree(p, q)
CURRENT ROOT VALUES:
p.val = 1
q.val = 1
STEP 1: CHECK BOTH NODES ARE NONE
--------------------------------------------------------
False and False
Result:
False
Continue.
STEP 2: CHECK WHETHER ONE NODE IS NONE
--------------------------------------------------------
False or False
Result:
False
Continue.
STEP 3: COMPARE ROOT VALUES
--------------------------------------------------------
1 != 1
Result:
False
Continue.
STEP 4: COMPARE LEFT SUBTREES
--------------------------------------------------------
Call:
isSameTree(p.left, q.left)
CURRENT NODES:
p.left = TreeNode(2)
q.left = None
Check whether both are None:
False
Check whether one is None:
True
Why?
p.left is not None.
q.left is None.
Therefore:
return False
IMPORTANT:
We found a structural difference.
The first tree has a left child.
The second tree does not.
The recursive left comparison returns False.
STEP 5: FINAL RESULT
--------------------------------------------------------
The complete expression is:
False and self.isSameTree(p.right, q.right)
Because the left side of the AND operator is already False:
The result of the entire expression must be False.
Python uses short-circuit evaluation.
Therefore:
It does not need to evaluate the right-side recursive call.
FINAL OUTPUT:
False
THE TWO TREES ARE NOT IDENTICAL.
8. WHY DO WE USE DEPTH-FIRST SEARCH (DFS)?
--------------------------------------------------------
DFS means Depth-First Search.
It explores a tree by going deeper into one branch before moving to another branch.
In our algorithm:
1. Start at the root.
2. Compare the left subtree.
3. Continue exploring its children.
4. Return to the previous recursive call.
5. Compare the right subtree.
6. Continue until all necessary comparisons are complete.
Example:
       1
      / \
     2   3
DFS comparison order:
1 -> 2 -> 3
More precisely:
We compare node 1.
Then we recursively compare the entire left subtree rooted at 2.
After that, we recursively compare the entire right subtree rooted at 3.
IMPORTANT:
The algorithm does not need to store all nodes in another data structure.
The Python call stack manages the recursive function calls.
9. TIME COMPLEXITY
--------------------------------------------------------
O(N)
Where:
N = Number of nodes in the smaller tree when comparing two trees.
Let:
M = Number of nodes in tree p.
N = Number of nodes in tree q.
1. NODE COMPARISONS
Each corresponding pair of nodes is compared at most once.
For every pair:
1. Check whether both nodes are None.
2. Check whether one node is None.
3. Compare their values.
4. Compare their children.
If the trees are identical:
We visit every node in both trees.
The number of comparisons is proportional to the number of nodes.
Therefore:
TIME COMPLEXITY = O(N)
For two trees with different sizes:
The algorithm can stop when it discovers a structural difference.
The worst-case number of comparisons is proportional to the smaller tree's size.
Therefore:
TIME COMPLEXITY = O(min(M, N))
IMPORTANT:
The algorithm does not repeatedly compare the same subtree.
Each corresponding position is visited at most once.
10. SPACE COMPLEXITY
--------------------------------------------------------
O(H)
Where:
H = Maximum recursion depth.
The recursive calls are stored in Python's call stack.
1. RECURSION STACK
Every recursive call creates a new function execution context.
That context remains active until its recursive calls return.
Example:
       1
      /
     2
    /
   3
The recursion can go through:
1 -> 2 -> 3
Each call remains active while the next call executes.
Therefore:
The recursion stack grows with the tree height.
2. BALANCED TREE
For a balanced binary tree:
The height is approximately log(N).
Therefore:
SPACE COMPLEXITY = O(log N)
3. SKEWED TREE
For a completely one-sided tree:
The height can become N.
Example:
1
 \
  2
   \
    3
     \
      4
Therefore:
SPACE COMPLEXITY = O(N)
TOTAL SPACE COMPLEXITY:
O(H)
Worst case:
O(N)
IMPORTANT:
We do not create another list or dictionary to store the nodes.
The main additional memory comes from recursion.
11. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: BOTH TREES ARE EMPTY
Input:
p = None
q = None
Expected:
True
Reason:
Both trees have no nodes.
Their structures are identical.
EDGE CASE 2: ONLY THE FIRST TREE IS EMPTY
Input:
p = None
q = [1]
Expected:
False
Reason:
The first tree is empty.
The second tree contains a node.
Their structures are different.
EDGE CASE 3: ONLY THE SECOND TREE IS EMPTY
Input:
p = [1]
q = None
Expected:
False
Reason:
The first tree contains a node.
The second tree is empty.
EDGE CASE 4: ONE NODE IN EACH TREE
Input:
p = [1]
q = [1]
Expected:
True
Reason:
Both trees contain one node with the same value.
EDGE CASE 5: DIFFERENT ROOT VALUES
Input:
p = [1]
q = [2]
Expected:
False
Reason:
1 != 2
EDGE CASE 6: SAME VALUES AND SAME STRUCTURE
Input:
p = [1, 2, 3]
q = [1, 2, 3]
Expected:
True
Reason:
All corresponding values and structures match.
EDGE CASE 7: SAME VALUES BUT DIFFERENT STRUCTURE
Input:
p = [1, 2]
q = [1, None, 2]
Expected:
False
Reason:
One tree has a left child.
The other tree has a right child.
EDGE CASE 8: DIFFERENT LEFT CHILD VALUES
Input:
p = [1, 2, 3]
q = [1, 4, 3]
Expected:
False
Reason:
2 != 4
EDGE CASE 9: DIFFERENT RIGHT CHILD VALUES
Input:
p = [1, 2, 3]
q = [1, 2, 4]
Expected:
False
Reason:
3 != 4
EDGE CASE 10: NEGATIVE NODE VALUES
Input:
p = [-1, -2, -3]
q = [-1, -2, -3]
Expected:
True
Reason:
All corresponding values are equal.
Negative values are valid binary tree node values.
EDGE CASE 11: DIFFERENT TREE HEIGHTS
Input:
p = [1, 2]
q = [1, 2, 3]
Expected:
False
Reason:
The second tree contains an additional node.
EDGE CASE 12: IDENTICAL DEEPER TREES
Input:
p = [1, 2, 3, 4, 5]
q = [1, 2, 3, 4, 5]
Expected:
True
Reason:
All corresponding nodes and structures match.
12. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Input:
p = [1, 2, 3]
q = [1, 2, 3]
Expected:
True
Test 2:
Input:
p = [1, 2]
q = [1, None, 2]
Expected:
False
Test 3:
Input:
p = [1, 2, 1]
q = [1, 1, 2]
Expected:
False
Test 4:
Input:
p = None
q = None
Expected:
True
Test 5:
Input:
p = None
q = [1]
Expected:
False
Test 6:
Input:
p = [1]
q = [1]
Expected:
True
Test 7:
Input:
p = [1]
q = [2]
Expected:
False
Test 8:
Input:
p = [1, 2, 3]
q = [1, 4, 3]
Expected:
False
Test 9:
Input:
p = [-1, -2, -3]
q = [-1, -2, -3]
Expected:
True
Test 10:
Input:
p = [1, 2, 3, 4, 5]
q = [1, 2, 3, 4, 5]
Expected:
True
========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand the Same Tree problem.
[ ] I understand what makes two binary trees identical.
[ ] I understand why both values and structure must match.
[ ] I understand what a TreeNode represents.
[ ] I understand the purpose of val, left, and right.
[ ] I understand what None means in a binary tree.
[ ] I understand the Solution class.
[ ] I understand the isSameTree() function.
[ ] I understand self.
[ ] I understand Optional[TreeNode].
[ ] I understand why the function returns a Boolean.
[ ] I understand why we check whether both nodes are None.
[ ] I understand why two missing nodes return True.
[ ] I understand why we check whether one node is None.
[ ] I understand why one missing node returns False.
[ ] I understand the difference between and and or.
[ ] I understand why we compare p.val and q.val.
[ ] I understand the != comparison operator.
[ ] I understand why different node values return False.
[ ] I understand what recursion means.
[ ] I understand how a function calls itself.
[ ] I understand why we recursively compare left children.
[ ] I understand why we recursively compare right children.
[ ] I understand why left must be compared with left.
[ ] I understand why right must be compared with right.
[ ] I understand the purpose of the AND operator in the return statement.
[ ] I understand why both recursive calls must return True.
[ ] I understand the three recursion stopping conditions.
[ ] I understand how the recursive calls return their results.
[ ] I understand the complete dry run.
[ ] I understand Python short-circuit evaluation.
[ ] I understand why this approach is DFS.
[ ] I understand how the recursion stack works.
[ ] I understand why time complexity is O(min(M, N)).
[ ] I understand why space complexity is O(H).
[ ] I understand why worst-case space complexity is O(N).
[ ] I understand all the important edge cases.
[ ] I can convert the original Java solution into Python.
[ ] I can write this recursive solution without looking.
========================================================
"""
# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------
from collections import deque
def build_tree(values):
    # Return None when the input list is empty
    if not values:
        return None
    # Create the root node
    root = TreeNode(values[0])
    # Store nodes whose children have not been assigned
    queue = deque([root])
    # Track the current position in the input list
    i = 1
    # Continue until all values have been processed
    while queue and i < len(values):
        # Get the next parent node
        current = queue.popleft()
        # Assign its left child if a value exists
        if i < len(values) and values[i] is not None:
            current.left = TreeNode(values[i])
            queue.append(current.left)
        # Move to the next input position
        i += 1
        # Assign its right child if a value exists
        if i < len(values) and values[i] is not None:
            current.right = TreeNode(values[i])
            queue.append(current.right)
        # Move to the next input position
        i += 1
    # Return the completed binary tree
    return root
solution = Solution()
test_cases = [
    ([1, 2, 3], [1, 2, 3], True),
    ([1, 2], [1, None, 2], False),
    ([1, 2, 1], [1, 1, 2], False),
    ([], [], True),
    ([], [1], False),
    ([1], [1], True),
    ([1], [2], False),
    ([1, 2, 3], [1, 4, 3], False),
    ([-1, -2, -3], [-1, -2, -3], True),
    ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], True)
]
passed = 0
print("SAME TREE - TEST RESULTS")
print("------------------------")
for p_values, q_values, expected in test_cases:
    # Convert the input lists into binary trees
    p = build_tree(p_values)
    q = build_tree(q_values)
    # Execute the solution
    result = solution.isSameTree(p, q)
    # Display the test information
    print("Tree p:", p_values)
    print("Tree q:", q_values)
    print("Expected:", expected)
    print("Actual:", result)
    # Check whether the solution is correct
    if result == expected:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("------------------------")
# Display the final test results
print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")
