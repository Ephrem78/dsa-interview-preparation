"""
========================================================
PROBLEM: INVERT BINARY TREE
TOPIC: BINARY TREE + RECURSION
APPROACH: DEPTH-FIRST SEARCH (DFS) + RECURSIVE SUBTREE SWAP
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given the root of a binary tree, invert the tree and return its root.
Inverting a binary tree means:
- Every node keeps its value.
- Every node's left child and right child exchange positions.
- This change happens at EVERY node in the tree.
A binary tree is a structure in which each node has:
1. A value.
2. A left child reference.
3. A right child reference.
A child can be another node or None.
IMPORTANT:
We are NOT reversing the values.
We are changing the connections between the nodes.
EXAMPLE 1:
Input:
root = [4, 2, 7, 1, 3, 6, 9]
Original tree:
          4
        /   \\
       2     7
      / \\   / \\
     1   3 6   9
Output:
[4, 7, 2, 9, 6, 3, 1]
Inverted tree:
          4
        /   \\
       7     2
      / \\   / \\
     9   6 3   1
Explanation:
- At node 4, children 2 and 7 exchange positions.
- At node 2, children 1 and 3 exchange positions.
- At node 7, children 6 and 9 exchange positions.
EXAMPLE 2:
Input:
root = [2, 1, 3]
Original tree:
      2
     / \\
    1   3
Output:
[2, 3, 1]
Inverted tree:
      2
     / \\
    3   1
IMPORTANT:
The root remains the root.
Only the left and right child connections are exchanged.
2. UNDERSTANDING THE INPUT REPRESENTATION
--------------------------------------------------------
LeetCode commonly represents a binary tree using a list in level order.
Example:
[4, 2, 7, 1, 3, 6, 9]
This list describes the tree level by level:
- First value: root.
- Next values: children of the root.
- Next values: children of those nodes, from left to right.
The list is a convenient representation for the problem.
Inside the algorithm, we do NOT invert the list directly.
We work with TreeNode objects and their left/right references.
A TreeNode object looks like:
TreeNode(
    val = 4,
    left = another TreeNode,
    right = another TreeNode
)
IMPORTANT:
The LeetCode function receives the root TreeNode object.
It does not normally receive the level-order list itself.
3. MY APPROACH: RECURSION + SWAPPING CHILDREN
--------------------------------------------------------
We solve the problem by using recursion.
RECURSION means:
A function calls itself to solve a smaller version of the same problem.
The main idea:
At each node:
1. If the node is None, stop and return None.
2. Invert the original right subtree.
3. Invert the original left subtree.
4. Put the inverted right subtree on the node's left.
5. Put the inverted left subtree on the node's right.
6. Return the current node.
WHY DOES THIS WORK?
--------------------------------------------------------
A binary tree is made of smaller binary trees.
For any current node:
- Its left child is the root of its left subtree.
- Its right child is the root of its right subtree.
To invert the whole tree:
- We must invert the left subtree.
- We must invert the right subtree.
- We must exchange where those two resulting subtrees are connected.
We repeat the same process at every node.
IMPORTANT:
We do not need to create a new tree.
We change the left and right references of the existing nodes.
Therefore, the original tree is modified in place.
4. UNDERSTANDING THE RECURSIVE PROCESS
--------------------------------------------------------
Consider this tree:
          4
        /   \\
       2     7
      / \\   / \\
     1   3 6   9
At node 4:
- Original left subtree starts at node 2.
- Original right subtree starts at node 7.
We recursively invert both subtrees.
Then we connect:
- The inverted right subtree to root.left.
- The inverted left subtree to root.right.
The same operation happens at nodes 2 and 7.
At a leaf node, both children are None.
The recursive calls return None.
Swapping None with None changes nothing.
WHAT IS A SUBTREE?
--------------------------------------------------------
A subtree is a node together with all of its descendants.
For example, in the tree above:
- The subtree rooted at 2 contains 2, 1, and 3.
- The subtree rooted at 7 contains 7, 6, and 9.
WHY CAN WE USE RECURSION?
--------------------------------------------------------
Each subtree is itself a binary tree.
The rule for inverting a smaller tree is exactly the same as the rule
for inverting the complete tree.
This is the key property that makes recursion suitable.
5. PYTHON SOLUTION
--------------------------------------------------------
The following is a complete, runnable Python file.
LeetCode already provides TreeNode, but we define it here so that
the examples and test runner can run in VS Code.
"""
# ------------------------------------------------------
# TREE NODE DEFINITION
# ------------------------------------------------------
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        # Store the value represented by this node.
        self.val = val
        # Store a reference to the left child node.
        self.left = left
        # Store a reference to the right child node.
        self.right = right
# ------------------------------------------------------
# SOLUTION
# ------------------------------------------------------
class Solution:
    def invertTree(self, root):
        # BASE CASE:
        # An empty tree or missing child has nothing to invert.
        if root is None:
            return None
        # Recursively invert the ORIGINAL right subtree.
        right = self.invertTree(root.right)
        # Recursively invert the ORIGINAL left subtree.
        left = self.invertTree(root.left)
        # Put the inverted original right subtree on the left.
        root.left = right
        # Put the inverted original left subtree on the right.
        root.right = left
        # Return the root of this inverted subtree.
        return root
"""
6. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
A. UNDERSTAND THE METHOD SIGNATURE
--------------------------------------------------------
class Solution:
Creates a class named Solution.
LeetCode expects the solution method to be inside this class.
def invertTree(self, root):
Defines the method that inverts the binary tree.
self:
Refers to the current Solution object.
Python passes it automatically when the method is called through an object.
root:
A reference to the root TreeNode of the tree or subtree we are currently
processing.
IMPORTANT:
During recursion, root does not always refer to the original tree root.
It refers to the current node being processed in that recursive call.
B. UNDERSTAND THE BASE CASE
--------------------------------------------------------
if root is None:
    return None
This checks whether the current node reference is None.
None means:
- There is no node here.
- The tree is empty, or
- We have reached a missing child.
WHY DO WE NEED THIS?
--------------------------------------------------------
The recursive function keeps moving from a parent node to its children.
Eventually, it reaches a child position that has no node.
For example:
    2
   / \\
  1   3
Node 1 has:
left = None
right = None
When recursion reaches node 1, it calls:
invertTree(None)
invertTree(None)
The base case returns None for both calls.
WHY DOES THE FUNCTION RETURN NONE?
--------------------------------------------------------
Because a missing child remains a missing child after inversion.
There is no node to swap or process.
The base case also stops recursion.
Without it, the function would keep trying to access children of None
and would cause an error.
IMPORTANT:
The base case is not saying that the whole tree is empty.
It may simply mean that one child position is empty.
C. UNDERSTAND THE RIGHT RECURSIVE CALL
--------------------------------------------------------
right = self.invertTree(root.right)
Break it into parts:
root.right
Gets the current node's original right child.
self.invertTree(...)
Calls the same method to invert the subtree starting at that child.
right =
Stores the root reference returned by that recursive call.
Example:
          4
        /   \\
       2     7
            / \\
           6   9
At root 4:
root.right is node 7.
The call:
self.invertTree(root.right)
means:
Invert the subtree rooted at node 7.
When that call finishes, right stores the root of the inverted
subtree that originally started at node 7.
IMPORTANT:
The variable right stores a TreeNode reference or None.
It does not store the integer value of the node.
D. UNDERSTAND THE LEFT RECURSIVE CALL
--------------------------------------------------------
left = self.invertTree(root.left)
root.left:
Gets the current node's original left child.
self.invertTree(root.left):
Recursively inverts the subtree that originally started at the left child.
left:
Stores the returned root reference of that inverted subtree.
WHY ARE THESE CALLS MADE BEFORE THE ASSIGNMENTS?
--------------------------------------------------------
We first save the results of both recursive calls.
At this point:
- right contains the inverted original right subtree.
- left contains the inverted original left subtree.
Only after both results have been saved do we change root.left and
root.right.
This makes the intended exchange clear and prevents us from losing
the original child reference before processing it.
IMPORTANT:
The Java code uses the same order:
right recursive call first, then left recursive call.
E. UNDERSTAND THE LEFT ASSIGNMENT
--------------------------------------------------------
root.left = right
This changes the current node's left child reference.
It means:
The left child of the current root becomes the root of the
inverted original right subtree.
Before:
root.left points to the original left subtree.
root.right points to the original right subtree.
After this assignment:
root.left points to the inverted original right subtree.
F. UNDERSTAND THE RIGHT ASSIGNMENT
--------------------------------------------------------
root.right = left
This changes the current node's right child reference.
It means:
The right child of the current root becomes the root of the
inverted original left subtree.
After both assignments:
- The original right subtree is now connected on the left.
- The original left subtree is now connected on the right.
The current node has been inverted.
G. UNDERSTAND THE RETURN STATEMENT
--------------------------------------------------------
return root
Returns the current node after its two child subtrees have been inverted
and exchanged.
WHY RETURN ROOT?
--------------------------------------------------------
A recursive call must give its caller the root of the subtree it has
finished processing.
Example:
When invertTree(root.right) finishes, it returns the root reference
of that inverted subtree.
The parent stores that returned reference in a variable and connects
it to the correct child position.
The first call is:
Solution().invertTree(original_root)
That call returns the root of the complete inverted tree.
IMPORTANT:
We return the same current node object.
We do not create a replacement node.
7. COMPLETE DRY RUN
--------------------------------------------------------
Input:
root = [4, 2, 7, 1, 3, 6, 9]
Original tree:
          4
        /   \\
       2     7
      / \\   / \\
     1   3 6   9
We call:
invertTree(node_4)
For clarity:
- node_4 means the TreeNode whose value is 4.
- node_2 means the TreeNode whose value is 2.
- And so on.
CALL 1: invertTree(node_4)
--------------------------------------------------------
root = node_4
root is not None, so the base case does not return.
STEP 1:
right = invertTree(root.right)
root.right is node_7.
The function pauses this call and starts processing node_7.
CALL 2: invertTree(node_7)
--------------------------------------------------------
root = node_7
root is not None.
STEP 1:
right = invertTree(root.right)
root.right is node_9.
Start processing node_9.
CALL 3: invertTree(node_9)
--------------------------------------------------------
Node 9 is a leaf.
root.right is None.
Call invertTree(None).
CALL 4: invertTree(None)
--------------------------------------------------------
root is None.
The base case returns None.
Therefore, in CALL 3:
right = None
STEP 2:
left = invertTree(root.left)
root.left is None.
Start another call with None.
CALL 5: invertTree(None)
--------------------------------------------------------
The base case returns None.
Therefore, in CALL 3:
left = None
STEP 3:
root.left = right
root.left = None
STEP 4:
root.right = left
root.right = None
STEP 5:
return root
Node 9 is returned.
Its structure remains:
9
BACK TO CALL 2: invertTree(node_7)
--------------------------------------------------------
The right recursive call has finished.
right = node_9
STEP 2:
left = invertTree(root.left)
root.left is node_6.
Start processing node_6.
CALL 6: invertTree(node_6)
--------------------------------------------------------
Node 6 is a leaf.
Its right child is None, so that recursive call returns None.
Its left child is None, so that recursive call returns None.
Then:
root.left = None
root.right = None
return node_6
BACK TO CALL 2:
left = node_6
STEP 3:
root.left = right
root.left = node_9
STEP 4:
root.right = left
root.right = node_6
Node 7 is now:
    7
   / \\
  9   6
STEP 5:
return node_7
BACK TO CALL 1: invertTree(node_4)
--------------------------------------------------------
The original right subtree has been inverted.
right = node_7
Its structure is now:
    7
   / \\
  9   6
STEP 2:
left = invertTree(root.left)
root.left is node_2.
Start processing node_2.
CALL 7: invertTree(node_2)
--------------------------------------------------------
root = node_2
STEP 1:
right = invertTree(root.right)
root.right is node_3.
Start processing node_3.
CALL 8: invertTree(node_3)
--------------------------------------------------------
Node 3 is a leaf.
Its right child is None; return None.
Its left child is None; return None.
Assign:
root.left = None
root.right = None
Return node_3.
BACK TO CALL 7:
right = node_3
STEP 2:
left = invertTree(root.left)
root.left is node_1.
Start processing node_1.
CALL 9: invertTree(node_1)
--------------------------------------------------------
Node 1 is a leaf.
Its right child is None; return None.
Its left child is None; return None.
Assign:
root.left = None
root.right = None
Return node_1.
BACK TO CALL 7:
left = node_1
STEP 3:
root.left = right
root.left = node_3
STEP 4:
root.right = left
root.right = node_1
Node 2 is now:
    2
   / \\
  3   1
STEP 5:
return node_2
BACK TO CALL 1: invertTree(node_4)
--------------------------------------------------------
The original left subtree has been inverted.
left = node_2
Its structure is now:
    2
   / \\
  3   1
FINAL STEPS AT NODE 4:
--------------------------------------------------------
We now have both recursive results:
right = node_7
left = node_2
STEP 3:
root.left = right
The left child of node 4 becomes node 7.
STEP 4:
root.right = left
The right child of node 4 becomes node 2.
The final tree is:
          4
        /   \\
       7     2
      / \\   / \\
     9   6 3   1
STEP 5:
return root
The function returns node 4, which is the root of the inverted tree.
FINAL OUTPUT:
[4, 7, 2, 9, 6, 3, 1]
DRY RUN SUMMARY:
--------------------------------------------------------
Node processed | Original left | Original right | New left | New right
4              | 2              | 7              | 7        | 2
7              | 6              | 9              | 9        | 6
2              | 1              | 3              | 3        | 1
6              | None           | None           | None     | None
9              | None           | None           | None     | None
1              | None           | None           | None     | None
3              | None           | None           | None     | None
IMPORTANT:
The recursive calls process child subtrees before the current node's
final assignments. This is a depth-first recursive process.
8. UNDERSTANDING THE RECURSION ORDER
--------------------------------------------------------
The code follows this order for each node:
1. Invert the right subtree.
2. Invert the left subtree.
3. Swap the returned subtree references.
This is a form of depth-first search (DFS).
WHY DOES THE CODE CALL RIGHT BEFORE LEFT?
--------------------------------------------------------
It does not have to.
We could call the left subtree first and the right subtree second,
then swap the results.
The given Java code calls right first, so this Python translation
preserves that exact order.
IMPORTANT:
The final inverted tree is the same whichever child is processed first,
as long as both subtrees are inverted and then exchanged correctly.
9. WHY DO WE USE RECURSION INSTEAD OF SEARCHING?
--------------------------------------------------------
We are not looking for a particular value.
We must visit every node because every node's children must be swapped.
Recursion naturally follows the tree:
- Start at the root.
- Visit its child subtrees.
- Continue until missing children are reached.
- Return after each subtree has been processed.
A tree is not a simple list.
Each node can branch into two child references.
Recursion lets us solve each smaller subtree using the same rule.
10. TIME COMPLEXITY
--------------------------------------------------------
TIME COMPLEXITY = O(N)
Where:
N = Number of nodes in the binary tree.
WHY O(N)?
--------------------------------------------------------
Every real node is processed exactly once.
At each node, we perform a fixed amount of work:
- Check whether root is None.
- Make recursive calls for its two child references.
- Assign root.left.
- Assign root.right.
- Return root.
The work at one node is O(1), excluding the work done by recursive calls.
Across N nodes:
O(1) + O(1) + ... + O(1)  (N nodes)
Total:
O(N)
IMPORTANT:
We cannot invert the whole tree without visiting its nodes.
Therefore, O(N) time is optimal for this task.
11. SPACE COMPLEXITY
--------------------------------------------------------
A. RECURSION STACK SPACE
--------------------------------------------------------
SPACE COMPLEXITY = O(H)
Where:
H = Height of the binary tree.
Each recursive call uses a stack frame.
A stack frame stores information needed to continue that call after
its child call returns.
The maximum number of active calls at one time follows one path
from the root down to a leaf or missing child.
BALANCED TREE:
If the tree is balanced, its height is approximately log N.
Recursion stack space:
O(log N)
SKEWED TREE:
If each node has only one child, the tree can look like a chain.
Its height can be N.
Recursion stack space:
O(N)
OVERALL AUXILIARY SPACE:
O(H)
IMPORTANT:
The algorithm changes the existing nodes.
It does not create a second tree.
The recursion call stack is the main extra space used.
12. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: EMPTY TREE
Input:
root = []
Meaning:
root is None.
Expected:
[]
Reason:
The base case immediately returns None.
There are no nodes to invert.
EDGE CASE 2: TREE WITH ONE NODE
Input:
root = [1]
Tree:
1
Expected:
[1]
Reason:
Both children are None.
Swapping None and None does not change the tree.
EDGE CASE 3: ROOT WITH TWO CHILDREN
Input:
root = [2, 1, 3]
Original:
  2
 / \\
1   3
Expected:
[2, 3, 1]
Reason:
The root's left and right child references exchange positions.
EDGE CASE 4: ROOT WITH ONLY A LEFT CHILD
Input:
root = [2, 1]
Original:
  2
 /
1
Expected:
[2, None, 1]
Reason:
The left child becomes the right child.
The missing right child becomes the left child.
EDGE CASE 5: ROOT WITH ONLY A RIGHT CHILD
Input:
root = [2, None, 3]
Original:
2
 \\
  3
Expected:
[2, 3]
Reason:
The right child becomes the left child.
EDGE CASE 6: COMPLETE TREE
Input:
root = [4, 2, 7, 1, 3, 6, 9]
Expected:
[4, 7, 2, 9, 6, 3, 1]
Reason:
Every node has its children exchanged.
EDGE CASE 7: LEFT-SKEWED TREE
Input:
root = [1, 2, None, 3]
Original:
  1
 /
2
/
3
Expected:
[1, None, 2, None, 3]
Reason:
Each left child becomes a right child.
EDGE CASE 8: RIGHT-SKEWED TREE
Input:
root = [1, None, 2, None, 3]
Original:
1
 \\
  2
   \\
    3
Expected:
[1, 2, None, 3]
Reason:
Each right child becomes a left child.
EDGE CASE 9: NEGATIVE AND ZERO VALUES
Input:
root = [0, -1, 2]
Expected:
[0, 2, -1]
Reason:
The algorithm changes references, not values.
Negative values and zero do not require special handling.
EDGE CASE 10: TREE WITH MISSING CHILDREN AT DIFFERENT LEVELS
Input:
root = [1, 2, 3, None, 4, 5]
Expected:
[1, 3, 2, None, 5, 4]
Reason:
Each existing node's left and right references are exchanged.
Missing child positions are preserved in their mirrored positions.
13. MY OWN TEST CASES
--------------------------------------------------------
TEST 1: BASIC EXAMPLE
Input:
[4, 2, 7, 1, 3, 6, 9]
Expected:
[4, 7, 2, 9, 6, 3, 1]
TEST 2: THREE NODES
Input:
[2, 1, 3]
Expected:
[2, 3, 1]
TEST 3: EMPTY TREE
Input:
[]
Expected:
[]
TEST 4: ONE NODE
Input:
[1]
Expected:
[1]
TEST 5: ONLY LEFT CHILD
Input:
[2, 1]
Expected:
[2, None, 1]
TEST 6: ONLY RIGHT CHILD
Input:
[2, None, 3]
Expected:
[2, 3]
TEST 7: LEFT-SKEWED TREE
Input:
[1, 2, None, 3]
Expected:
[1, None, 2, None, 3]
TEST 8: RIGHT-SKEWED TREE
Input:
[1, None, 2, None, 3]
Expected:
[1, 2, None, 3]
TEST 9: NEGATIVE AND ZERO VALUES
Input:
[0, -1, 2]
Expected:
[0, 2, -1]
TEST 10: MISSING CHILDREN AT DIFFERENT LEVELS
Input:
[1, 2, 3, None, 4, 5]
Expected:
[1, 3, 2, None, 5, 4]
14. MY LEARNING CHECKLIST
--------------------------------------------------------
[ ] I understand what a binary tree is.
[ ] I understand what the root node represents.
[ ] I understand what left and right child references represent.
[ ] I understand what None means in a tree.
[ ] I understand what a subtree is.
[ ] I understand what it means to invert a binary tree.
[ ] I understand that inversion changes references, not node values.
[ ] I understand why every node must be processed.
[ ] I understand what recursion means.
[ ] I understand why this problem can be solved recursively.
[ ] I understand why root is the current node in each recursive call.
[ ] I understand why the base case checks root is None.
[ ] I understand why the base case returns None.
[ ] I understand what root.right refers to.
[ ] I understand what root.left refers to.
[ ] I understand what the right variable stores.
[ ] I understand what the left variable stores.
[ ] I understand why the recursive calls happen before the assignments.
[ ] I understand what root.left = right does.
[ ] I understand what root.right = left does.
[ ] I understand why the two child references are exchanged.
[ ] I understand why the function returns root.
[ ] I can trace the recursive calls for a leaf node.
[ ] I can trace the recursive calls for a node with two children.
[ ] I can dry-run the complete example without looking at the explanation.
[ ] I understand why the original nodes are reused.
[ ] I understand why the algorithm visits every node once.
[ ] I understand why time complexity is O(N).
[ ] I understand what recursion stack space means.
[ ] I understand why auxiliary space is O(H).
[ ] I understand the difference between a balanced and skewed tree.
[ ] I can handle an empty tree.
[ ] I can handle a tree with one node.
[ ] I can handle a node with only a left child.
[ ] I can handle a node with only a right child.
[ ] I can implement the solution without looking at the code.
========================================================
FINAL ENGINEERING UNDERSTANDING
========================================================
The most important idea in this problem is:
At every node, invert both child subtrees and exchange their positions.
For the current node:
1. Recursively invert the original right subtree.
2. Recursively invert the original left subtree.
3. Assign the inverted right subtree to root.left.
4. Assign the inverted left subtree to root.right.
5. Return the current root.
BASE CASE:
If root is None, return None.
TIME:
O(N), because every node is processed once.
AUXILIARY SPACE:
O(H), because recursive calls use stack space proportional
to the height of the tree.
The algorithm modifies the existing tree in place.
It does not create a second tree.
========================================================
15. TEST RUNNER
--------------------------------------------------------
The helper functions below are included only to make this file
runnable in VS Code.
build_tree():
Converts a level-order Python list into linked TreeNode objects.
tree_to_list():
Converts the TreeNode structure back into level-order form.
It removes unnecessary trailing None values.
run_tests():
Builds each test tree, runs invertTree(), converts the result
back to a list, and compares it with the expected output.
NOTE:
LeetCode normally supplies TreeNode and the input tree.
The helper functions are for local practice and testing.
"""
from collections import deque
def build_tree(values):
    # An empty list represents an empty tree.
    if not values:
        return None
    # Create the root from the first value.
    root = TreeNode(values[0])
    # The queue holds nodes whose children still need to be assigned.
    queue = deque([root])
    # index points to the next value in the level-order list.
    index = 1
    # Continue while there are parent nodes and unused input values.
    while queue and index < len(values):
        # Get the next parent node in level order.
        current = queue.popleft()
        # Read and connect the left child, if an input value remains.
        if index < len(values):
            left_value = values[index]
            index += 1
            if left_value is not None:
                current.left = TreeNode(left_value)
                queue.append(current.left)
        # Read and connect the right child, if an input value remains.
        if index < len(values):
            right_value = values[index]
            index += 1
            if right_value is not None:
                current.right = TreeNode(right_value)
                queue.append(current.right)
    return root
def tree_to_list(root):
    # An empty tree is represented by an empty list.
    if root is None:
        return []
    # Store nodes in level order, including None child positions.
    result = []
    queue = deque([root])
    while queue:
        current = queue.popleft()
        if current is None:
            result.append(None)
            continue
        result.append(current.val)
        queue.append(current.left)
        queue.append(current.right)
    # Trailing None values do not add information to the tree shape.
    while result and result[-1] is None:
        result.pop()
    return result
def run_tests():
    test_cases = [
        {
            "name": "Basic example",
            "input": [4, 2, 7, 1, 3, 6, 9],
            "expected": [4, 7, 2, 9, 6, 3, 1],
        },
        {
            "name": "Three nodes",
            "input": [2, 1, 3],
            "expected": [2, 3, 1],
        },
        {
            "name": "Empty tree",
            "input": [],
            "expected": [],
        },
        {
            "name": "One node",
            "input": [1],
            "expected": [1],
        },
        {
            "name": "Only left child",
            "input": [2, 1],
            "expected": [2, None, 1],
        },
        {
            "name": "Only right child",
            "input": [2, None, 3],
            "expected": [2, 3],
        },
        {
            "name": "Left-skewed tree",
            "input": [1, 2, None, 3],
            "expected": [1, None, 2, None, 3],
        },
        {
            "name": "Right-skewed tree",
            "input": [1, None, 2, None, 3],
            "expected": [1, 2, None, 3],
        },
        {
            "name": "Negative and zero values",
            "input": [0, -1, 2],
            "expected": [0, 2, -1],
        },
        {
            "name": "Missing children at different levels",
            "input": [1, 2, 3, None, 4, 5],
            "expected": [1, 3, 2, None, 5, 4],
        },
    ]
    passed = 0
    solution = Solution()
    print("INVERT BINARY TREE - TEST RESULTS")
    print("----------------------------------------------")
    for test in test_cases:
        # Build a fresh tree so each test is independent.
        root = build_tree(test["input"])
        # Invert the tree.
        inverted_root = solution.invertTree(root)
        # Convert the resulting tree into level-order list form.
        actual = tree_to_list(inverted_root)
        expected = test["expected"]
        print("Test:    ", test["name"])
        print("Input:   ", test["input"])
        print("Expected:", expected)
        print("Actual:  ", actual)
        if actual == expected:
            print("Status: PASS")
            passed += 1
        else:
            print("Status: FAIL")
        print("----------------------------------------------")
    print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")
if __name__ == "__main__":
    run_tests()
