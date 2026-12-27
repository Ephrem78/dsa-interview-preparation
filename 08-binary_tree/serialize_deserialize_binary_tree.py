
"""
========================================================
PROBLEM: SERIALIZE AND DESERIALIZE BINARY TREE
TOPIC: BINARY TREE
APPROACH: RECURSIVE PREORDER DFS
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given the root of a binary tree:
Design two functions:
1. serialize()
2. deserialize()
SERIALIZATION:
Convert a binary tree into a string.
DESERIALIZATION:
Convert the string back into the original binary tree.
In simple words:
Serialization means converting a tree into a string.
Deserialization means rebuilding the original tree from that string.
IMPORTANT:
We must preserve the original tree structure.
We cannot store only the node values.
We must also store information about missing children.
For this solution:
We use the string "null" to represent an empty node.
Example tree:
        1
       / \
      2   3
         / \
        4   5
Serialized result:
"1,2,null,null,3,4,null,null,5,null,null,"
WHY DO WE NEED NULL MARKERS?
Consider these two trees:
Tree A:
        1
       /
      2
Tree B:
        1
       / \
      2   3
If we store only node values, we cannot reliably reconstruct the original tree structure.
Therefore:
We store "null" whenever a child does not exist.
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
root = [1, 2, 3, None, None, 4, 5]
Output:
"1,2,null,null,3,4,null,null,5,null,null,"
Explanation:
We visit nodes using preorder traversal.
Preorder means:
1. Visit the root.
2. Visit the left subtree.
3. Visit the right subtree.
Traversal:
1 -> 2 -> null -> null -> 3 -> 4 -> null -> null -> 5 -> null -> null
Example 2:
Input:
root = []
Output:
"null,"
Explanation:
The tree is empty.
Therefore, serialization returns "null,".
Example 3:
Input:
root = [1]
Output:
"1,null,null,"
Explanation:
The tree contains one node.
Its left child is empty.
Its right child is empty.
Example 4:
Input:
root = [1, 2]
Output:
"1,2,null,null,null,"
Explanation:
The root is 1.
The left child is 2.
Both children of node 2 are empty.
The right child of node 1 is also empty.
3. MY APPROACH: RECURSIVE PREORDER DFS
--------------------------------------------------------
I use two main operations:
1. SERIALIZATION
2. DESERIALIZATION
Both operations use recursion.
A. SERIALIZATION
We use preorder DFS.
Preorder means:
ROOT -> LEFT -> RIGHT
MY STEPS:
1. Create an empty list called values.
2. Define a recursive helper function called dfs().
3. Pass the current node into dfs().
4. Check whether the current node is None.
5. If it is None:
   a. Add "null" to values.
   b. Stop processing this branch.
6. Otherwise:
   a. Add the current node's value to values.
   b. Recursively process its left child.
   c. Recursively process its right child.
7. Start the recursive function with the root.
8. Join all values using commas.
9. Return the resulting string.
B. DESERIALIZATION
We use the same preorder order.
MY STEPS:
1. Split the serialized string using commas.
2. Create an index called index.
3. Initialize index to zero.
4. Define a recursive helper function called dfs().
5. Read the next value from the list.
6. Move the index forward.
7. Check whether the value is "null".
8. If it is "null":
   a. Return None.
9. Otherwise:
   a. Convert the string into an integer.
   b. Create a new TreeNode.
   c. Recursively reconstruct its left child.
   d. Recursively reconstruct its right child.
10. Return the reconstructed root.
IMPORTANT:
Serialization and deserialization must follow exactly the same order.
Serialization:
ROOT -> LEFT -> RIGHT
Deserialization:
ROOT -> LEFT -> RIGHT
4. PYTHON SOLUTION
--------------------------------------------------------
"""
from typing import Optional
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        values = []
        def dfs(node):
            if node is None:
                values.append("null")
                return
            values.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return ",".join(values) + ","
    def deserialize(self, data: str) -> Optional[TreeNode]:
        strs = data.split(",")
        index = 0
        def dfs():
            nonlocal index
            if strs[index] == "null":
                index += 1
                return None
            root = TreeNode(int(strs[index]))
            index += 1
            root.left = dfs()
            root.right = dfs()
            return root
        return dfs()
"""
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
class TreeNode:
Creates a class representing one node in a binary tree.
Each node contains:
1. val: The node's value.
2. left: Reference to its left child.
3. right: Reference to its right child.
Example:
root = TreeNode(1)
This creates:
    1
A. CREATE THE CODEC CLASS
--------------------------------------------------------
class Codec:
Creates the class responsible for serialization and deserialization.
LeetCode expects this class name for this problem.
We define two main functions:
serialize()
deserialize()
B. SERIALIZE FUNCTION
--------------------------------------------------------
def serialize(self, root: Optional[TreeNode]) -> str:
This function converts a binary tree into a string.
root:
The root node of the binary tree.
Optional[TreeNode]:
Means root can contain a TreeNode or None.
-> str:
Means the function returns a string.
C. CREATE THE VALUES LIST
--------------------------------------------------------
values = []
Creates an empty Python list.
We use this list to store the serialized values.
Example:
values = ["1", "2", "null"]
We store strings because the final output must be a string.
D. CREATE THE RECURSIVE DFS FUNCTION
--------------------------------------------------------
def dfs(node):
Creates a helper function.
It processes one node at a time.
The function calls itself to process:
1. The left child.
2. The right child.
This is recursion.
Recursion means:
A function calls itself to solve a smaller part of a problem.
E. CHECK WHETHER THE NODE IS EMPTY
--------------------------------------------------------
if node is None:
Checks whether the current node does not exist.
Example:
root = None
In this situation:
node is None
We must record this missing node.
F. ADD THE NULL MARKER
--------------------------------------------------------
values.append("null")
Adds the string "null" to the values list.
Why?
Because we must preserve the original tree structure.
Example:
    1
   /
  2
The right child of node 1 does not exist.
Therefore, we must record that missing child.
G. STOP THE CURRENT RECURSION
--------------------------------------------------------
return
Stops processing the current recursive function call.
Why?
Because an empty node has no children.
There is nothing else to process.
IMPORTANT:
This return does not stop the entire serialization process.
It only stops the current recursive call.
The parent function continues with its next instruction.
H. CONVERT THE NODE VALUE INTO A STRING
--------------------------------------------------------
values.append(str(node.val))
This line performs two operations.
PART 1:
node.val
Gets the value stored inside the current node.
Example:
node.val = 5
PART 2:
str(node.val)
Converts the integer into a string.
Example:
str(5) = "5"
PART 3:
values.append()
Adds the string to the values list.
Example:
values = ["1", "2", "3"]
IMPORTANT:
We use str() because join() works with strings.
I. PROCESS THE LEFT CHILD
--------------------------------------------------------
dfs(node.left)
Calls the same recursive function for the left child.
Example:
        1
       /
      2
When we process node 1:
dfs(node.left)
Moves to node 2.
The recursive function completely processes the left subtree before moving to the right subtree.
J. PROCESS THE RIGHT CHILD
--------------------------------------------------------
dfs(node.right)
Calls the recursive function for the right child.
This happens after the left subtree has been processed.
Therefore, our traversal order is:
ROOT -> LEFT -> RIGHT
This is preorder DFS.
K. START THE RECURSION
--------------------------------------------------------
dfs(root)
Starts serialization from the root node.
This is the first recursive function call.
All other calls happen from inside this function.
L. JOIN THE VALUES INTO A STRING
--------------------------------------------------------
return ",".join(values) + ","
This line converts the list into one string.
PART 1:
",".join(values)
Combines all strings using commas.
Example:
values = ["1", "2", "null", "null"]
Result:
"1,2,null,null"
PART 2:
+ ","
Adds a comma at the end.
Final result:
"1,2,null,null,"
IMPORTANT:
The final comma creates an empty string when we use split(",").
That empty string is ignored by our deserialization algorithm.
6. DESERIALIZATION EXPLANATION
--------------------------------------------------------
A. CREATE THE DESERIALIZE FUNCTION
--------------------------------------------------------
def deserialize(self, data: str) -> Optional[TreeNode]:
This function rebuilds the original binary tree.
data:
The serialized string.
-> Optional[TreeNode]:
The function returns a TreeNode or None.
B. SPLIT THE STRING
--------------------------------------------------------
strs = data.split(",")
The split() function divides a string into a list.
Example:
data = "1,2,null,null,3,null,null,"
After splitting:
strs = [
    "1",
    "2",
    "null",
    "null",
    "3",
    "null",
    "null",
    ""
]
IMPORTANT:
The last element is an empty string because our serialized string ends with a comma.
We never process this last element.
C. CREATE THE INDEX
--------------------------------------------------------
index = 0
Creates a variable that tracks our current position in the strs list.
Initially:
index = 0
We start reading from the first element.
Example:
strs = ["1", "2", "null", "null"]
index = 0
strs[index] = "1"
After processing the value:
index = 1
Now:
strs[index] = "2"
IMPORTANT:
We use an index instead of removing elements from the list.
This makes it easier to track our current position.
D. CREATE THE RECURSIVE FUNCTION
--------------------------------------------------------
def dfs():
Creates a recursive helper function.
It reads one serialized value at a time.
It reconstructs the corresponding tree node.
E. ACCESS THE OUTER INDEX VARIABLE
--------------------------------------------------------
nonlocal index
THIS IS AN IMPORTANT PYTHON CONCEPT.
The index variable was created inside deserialize().
The dfs() function is inside deserialize().
We want dfs() to modify the index variable belonging to deserialize().
The nonlocal keyword allows this.
Example:
index = 0
Inside dfs():
index += 1
Without nonlocal, Python would treat index as a local variable when we assign to it.
Therefore, we use:
nonlocal index
IMPORTANT:
nonlocal is used for variables defined in an enclosing function.
F. CHECK THE CURRENT VALUE
--------------------------------------------------------
if strs[index] == "null":
Checks whether the current serialized value represents an empty node.
Example:
strs = ["1", "2", "null", "null"]
When:
index = 2
Then:
strs[index] = "null"
The current node does not exist.
G. MOVE THE INDEX FORWARD
--------------------------------------------------------
index += 1
Moves to the next serialized value.
Example:
Before:
index = 2
After:
index = 3
We must move forward even when the value is "null".
Otherwise, the next recursive call would process the same value again.
H. RETURN NONE
--------------------------------------------------------
return None
Returns an empty child.
This tells the parent node that this child does not exist.
Example:
root.left = None
I. CREATE A NEW TREE NODE
--------------------------------------------------------
root = TreeNode(int(strs[index]))
This line performs three operations.
PART 1:
strs[index]
Gets the current serialized value.
Example:
strs[index] = "5"
PART 2:
int(strs[index])
Converts the string into an integer.
Example:
int("5") = 5
PART 3:
TreeNode(...)
Creates a new tree node.
Example:
root = TreeNode(5)
The new node contains:
root.val = 5
root.left = None
root.right = None
J. MOVE TO THE NEXT VALUE
--------------------------------------------------------
index += 1
We have already processed the current node.
Therefore, move to the next serialized value.
K. REBUILD THE LEFT SUBTREE
--------------------------------------------------------
root.left = dfs()
Calls dfs() to reconstruct the left child.
The returned node becomes the left child.
Example:
root.left = TreeNode(2)
If the next serialized value is "null":
root.left = None
IMPORTANT:
This recursive call reconstructs the entire left subtree before returning.
L. REBUILD THE RIGHT SUBTREE
--------------------------------------------------------
root.right = dfs()
Calls dfs() to reconstruct the right child.
The returned node becomes the right child.
This happens after the entire left subtree is reconstructed.
M. RETURN THE RECONSTRUCTED NODE
--------------------------------------------------------
return root
Returns the node after both children have been reconstructed.
This node becomes part of its parent's tree.
N. START DESERIALIZATION
--------------------------------------------------------
return dfs()
Starts reconstructing the tree from the first serialized value.
The first value represents the root.
The recursive calls reconstruct the remaining tree.
7. COMPLETE SERIALIZATION DRY RUN
--------------------------------------------------------
INPUT TREE:
        1
       / \
      2   3
         / \
        4   5
Initial state:
values = []
STEP 1:
dfs(root)
Current node:
1
Node is not None.
Add its value:
values = ["1"]
Process left child.
STEP 2:
dfs(node.left)
Current node:
2
Node is not None.
Add its value:
values = ["1", "2"]
Process left child of node 2.
STEP 3:
dfs(node.left)
Current node:
None
Add null:
values = ["1", "2", "null"]
Return.
STEP 4:
Process right child of node 2.
dfs(node.right)
Current node:
None
Add null:
values = ["1", "2", "null", "null"]
Return.
Node 2 is completely processed.
STEP 5:
Return to node 1.
Process its right child.
dfs(node.right)
Current node:
3
Add its value:
values = ["1", "2", "null", "null", "3"]
Process left child of node 3.
STEP 6:
dfs(node.left)
Current node:
4
Add its value:
values = ["1", "2", "null", "null", "3", "4"]
Process left child of node 4.
STEP 7:
Current node:
None
Add null:
values = ["1", "2", "null", "null", "3", "4", "null"]
Process right child of node 4.
Current node:
None
Add null:
values = [
    "1", "2", "null", "null",
    "3", "4", "null", "null"
]
Return.
STEP 8:
Return to node 3.
Process its right child.
Current node:
5
Add its value:
values = [
    "1", "2", "null", "null",
    "3", "4", "null", "null", "5"
]
Process left child of node 5.
Current node:
None
Add null.
Process right child of node 5.
Current node:
None
Add null.
FINAL VALUES:
[
    "1",
    "2",
    "null",
    "null",
    "3",
    "4",
    "null",
    "null",
    "5",
    "null",
    "null"
]
Join the values:
"1,2,null,null,3,4,null,null,5,null,null,"
FINAL SERIALIZED STRING:
"1,2,null,null,3,4,null,null,5,null,null,"
8. COMPLETE DESERIALIZATION DRY RUN
--------------------------------------------------------
INPUT:
data = "1,2,null,null,3,4,null,null,5,null,null,"
After splitting:
strs = [
    "1", "2", "null", "null",
    "3", "4", "null", "null",
    "5", "null", "null", ""
]
Initial state:
index = 0
STEP 1:
dfs()
Current value:
strs[0] = "1"
It is not null.
Create:
root = TreeNode(1)
Move index:
index = 1
Reconstruct left child.
STEP 2:
root.left = dfs()
Current value:
strs[1] = "2"
Create:
root.left = TreeNode(2)
Move index:
index = 2
Reconstruct the left child of node 2.
STEP 3:
Current value:
strs[2] = "null"
Return None.
index = 3
Therefore:
root.left.left = None
Reconstruct the right child of node 2.
STEP 4:
Current value:
strs[3] = "null"
Return None.
index = 4
Therefore:
root.left.right = None
Node 2 is completely reconstructed.
STEP 5:
Return to node 1.
Reconstruct its right child.
Current value:
strs[4] = "3"
Create:
root.right = TreeNode(3)
Move index:
index = 5
Reconstruct the left child of node 3.
STEP 6:
Current value:
strs[5] = "4"
Create:
root.right.left = TreeNode(4)
Move index:
index = 6
Reconstruct the left child of node 4.
Current value:
strs[6] = "null"
Return None.
index = 7
Reconstruct the right child of node 4.
Current value:
strs[7] = "null"
Return None.
index = 8
Node 4 is completely reconstructed.
STEP 7:
Return to node 3.
Reconstruct its right child.
Current value:
strs[8] = "5"
Create:
root.right.right = TreeNode(5)
Move index:
index = 9
Reconstruct the left child of node 5.
Current value:
strs[9] = "null"
Return None.
index = 10
Reconstruct the right child of node 5.
Current value:
strs[10] = "null"
Return None.
index = 11
Node 5 is completely reconstructed.
FINAL TREE:
        1
       / \
      2   3
         / \
        4   5
The original tree has been successfully reconstructed.
9. WHY PREORDER DFS WORKS
--------------------------------------------------------
Preorder means:
ROOT -> LEFT -> RIGHT
We always store the root before its children.
We also store null markers for missing children.
This provides enough information to reconstruct the tree.
IMPORTANT:
Every node has exactly two child positions:
1. Left child.
2. Right child.
Each child position is represented by either:
1. A real node value.
2. A null marker.
Therefore, the tree structure is preserved.
10. ITERATIVE APPROACH (ALTERNATIVE)
--------------------------------------------------------
The main solution uses recursion.
However, we can also use iteration.
Iteration means:
Using loops instead of recursive function calls.
For serialization:
We use a stack.
For deserialization:
We use a stack of nodes and their child positions.
IMPORTANT:
The iterative implementation below uses the same preorder format as the recursive solution.
A. ITERATIVE SERIALIZATION
--------------------------------------------------------
def serialize_iterative(self, root):
    values = []
    stack = [root]
    while stack:
        node = stack.pop()
        if node is None:
            values.append("null")
            continue
        values.append(str(node.val))
        stack.append(node.right)
        stack.append(node.left)
    return ",".join(values) + ","
WHY DO WE PUSH RIGHT BEFORE LEFT?
A stack follows LIFO:
Last In, First Out.
Therefore, the last element pushed is processed first.
We want:
ROOT -> LEFT -> RIGHT
So we push:
1. Right child.
2. Left child.
The left child is processed first.
B. ITERATIVE DESERIALIZATION
--------------------------------------------------------
def deserialize_iterative(self, data):
    strs = data.split(",")
    if strs[0] == "null":
        return None
    root = TreeNode(int(strs[0]))
    stack = [(root, 0)]
    index = 1
    while stack:
        node, child_position = stack.pop()
        if child_position == 0:
            value = strs[index]
            index += 1
            if value != "null":
                node.left = TreeNode(int(value))
                stack.append((node, 1))
                stack.append((node.left, 0))
            else:
                stack.append((node, 1))
        else:
            value = strs[index]
            index += 1
            if value != "null":
                node.right = TreeNode(int(value))
                stack.append((node.right, 0))
    return root
IMPORTANT:
The iterative deserialization implementation uses a stack containing:
(node, child_position)
child_position = 0:
The node's left child must be processed.
child_position = 1:
The node's right child must be processed.
We push the parent back onto the stack when its right child still needs processing.
This allows us to reconstruct the tree in preorder.
WHY I CHOOSE RECURSION AS THE MAIN SOLUTION:
1. The code is shorter.
2. It follows the natural structure of a binary tree.
3. Preorder DFS is easy to understand.
4. The serialization and deserialization logic are easier to explain in an interview.
WHEN ITERATION IS USEFUL:
1. When recursion depth could become too large.
2. When we want explicit control over traversal state.
3. When we want to avoid Python recursion-depth limitations.
IMPORTANT:
To keep the iterative implementation inside this file without executing it, place the following code in a multiline comment:
"""
def serialize_iterative(self, root):
    values = []
    stack = [root]
    while stack:
        node = stack.pop()
        if node is None:
            values.append("null")
            continue
        values.append(str(node.val))
        stack.append(node.right)
        stack.append(node.left)
    return ",".join(values) + ","
def deserialize_iterative(self, data):
    strs = data.split(",")
    if strs[0] == "null":
        return None
    root = TreeNode(int(strs[0]))
    stack = [(root, 0)]
    index = 1
    while stack:
        node, child_position = stack.pop()
        if child_position == 0:
            value = strs[index]
            index += 1
            if value != "null":
                node.left = TreeNode(int(value))
                stack.append((node, 1))
                stack.append((node.left, 0))
            else:
                stack.append((node, 1))
        else:
            value = strs[index]
            index += 1
            if value != "null":
                node.right = TreeNode(int(value))
                stack.append((node.right, 0))
    return root
"""
11. TIME COMPLEXITY
--------------------------------------------------------
O(N)
Where:
N = Number of nodes in the binary tree.
A. SERIALIZATION
Every node is visited exactly once.
For every node:
1. We read its value.
2. We add its value to the list.
3. We process its children.
We also record null child positions.
A binary tree with N nodes has N + 1 empty child positions.
Therefore, the number of serialized entries is:
N + (N + 1) = 2N + 1
The work is proportional to the number of nodes.
Serialization time:
O(N)
B. DESERIALIZATION
Every serialized entry is processed exactly once.
For every real node:
1. We read its value.
2. We create a TreeNode.
3. We reconstruct its left child.
4. We reconstruct its right child.
Null markers are also processed once.
Therefore:
Deserialization time = O(N)
FINAL TIME COMPLEXITY:
Serialization = O(N)
Deserialization = O(N)
12. SPACE COMPLEXITY
--------------------------------------------------------
O(N)
A. SERIALIZATION
VALUES LIST:
values = []
We store the serialized representation.
It contains 2N + 1 entries.
Therefore:
Space = O(N)
RECURSION STACK:
In the worst case, the tree is completely unbalanced.
Example:
1
 \
  2
   \
    3
     \
      4
The recursive calls can reach a depth of N.
Therefore:
Recursion stack = O(N)
Total auxiliary space, including the output list:
O(N)
B. DESERIALIZATION
STRS LIST:
strs = data.split(",")
Stores the serialized values.
Space = O(N)
RECURSION STACK:
In the worst case, recursion depth is N.
Space = O(N)
RECONSTRUCTED TREE:
The function creates N tree nodes.
The returned tree itself requires:
O(N) space
FINAL SPACE COMPLEXITY:
Serialization = O(N)
Deserialization = O(N)
IMPORTANT:
The output string and reconstructed tree are not normally counted as auxiliary working space when analyzing extra space alone.
The recursive call stack still requires O(H), where H is the tree height.
For a completely unbalanced tree, H = N.
For a balanced tree, H = log N.
13. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: EMPTY TREE
Input:
root = None
Expected serialized output:
"null,"
Expected deserialized tree:
None
Reason:
The root itself is empty.
EDGE CASE 2: ONE NODE
Input:
    1
Expected:
"1,null,null,"
Reason:
The root has no left or right child.
EDGE CASE 3: ONLY LEFT CHILD
Input:
    1
   /
  2
Expected:
"1,2,null,null,null,"
Reason:
The right child of node 1 is missing.
EDGE CASE 4: ONLY RIGHT CHILD
Input:
    1
     \
      2
Expected:
"1,null,2,null,null,"
Reason:
The left child of node 1 is missing.
EDGE CASE 5: COMPLETE BINARY TREE
Input:
        1
       / \
      2   3
     / \ / \
    4  5 6  7
Expected:
"1,2,4,null,null,5,null,null,3,6,null,null,7,null,null,"
EDGE CASE 6: LEFT-SKEWED TREE
Input:
        1
       /
      2
     /
    3
Expected:
"1,2,3,null,null,null,null,"
Reason:
Every node has only a left child, except the last node.
EDGE CASE 7: RIGHT-SKEWED TREE
Input:
    1
     \
      2
       \
        3
Expected:
"1,null,2,null,3,null,null,"
Reason:
Every node has only a right child, except the last node.
EDGE CASE 8: NEGATIVE VALUES
Input:
       -1
       / \
     -2  -3
Expected:
"-1,-2,null,null,-3,null,null,"
Reason:
Python's int() also supports negative numbers.
EDGE CASE 9: ZERO VALUE
Input:
    0
Expected:
"0,null,null,"
Reason:
Zero is a valid node value.
It must not be confused with None.
EDGE CASE 10: DUPLICATE VALUES
Input:
       1
      / \
     1   1
Expected:
"1,1,null,null,1,null,null,"
Reason:
We use the positions and null markers to preserve the tree structure.
Duplicate values do not create a problem.
14. IMPORTANT PYTHON CONCEPTS
--------------------------------------------------------
1. RECURSION
A function calls itself.
Example:
def dfs(node):
    if node is None:
        return
    dfs(node.left)
    dfs(node.right)
2. NONE
Represents the absence of a value or object.
In a binary tree:
node.left = None
Means the left child does not exist.
3. APPEND()
Adds an element to a list.
Example:
values = []
values.append("1")
Result:
["1"]
4. STR()
Converts a value into a string.
Example:
str(10)
Result:
"10"
5. JOIN()
Combines multiple strings into one string.
Example:
",".join(["1", "2", "3"])
Result:
"1,2,3"
6. SPLIT()
Divides a string into a list.
Example:
"1,2,3".split(",")
Result:
["1", "2", "3"]
7. INT()
Converts a string into an integer.
Example:
int("10")
Result:
10
8. NONLOCAL
Allows an inner function to modify a variable defined in its enclosing function.
Example:
index = 0
def dfs():
    nonlocal index
    index += 1
9. STACK
A data structure that follows:
LIFO = LAST IN, FIRST OUT
Python operations:
append() = Push
pop() = Remove the top element
10. PREORDER DFS
Traversal order:
ROOT -> LEFT -> RIGHT
15. RECURSIVE VS ITERATIVE APPROACH
--------------------------------------------------------
RECURSIVE APPROACH:
Uses recursive function calls.
Advantages:
1. Shorter code.
2. Natural for binary trees.
3. Easy to understand.
4. Easy to explain in interviews.
Disadvantages:
1. Uses the Python call stack.
2. Can hit Python's recursion-depth limit on very deep trees.
ITERATIVE APPROACH:
Uses an explicit stack.
Advantages:
1. Avoids recursive function calls.
2. Gives direct control over traversal.
3. Useful for very deep trees.
Disadvantages:
1. More complicated.
2. Requires manual management of traversal state.
3. Iterative deserialization is harder to explain.
MY INTERVIEW CHOICE:
I would present the recursive preorder DFS solution first.
Reason:
It is clear, concise, and directly matches the binary tree structure.
I would also explain that an iterative implementation is possible when recursion depth is a concern.
16. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Input: Empty tree
Expected: "null,"
Test 2:
Input: One node (1)
Expected: "1,null,null,"
Test 3:
Input: Root 1 with left child 2
Expected: "1,2,null,null,null,"
Test 4:
Input: Root 1 with right child 2
Expected: "1,null,2,null,null,"
Test 5:
Input: Root 1, children 2 and 3
Expected: "1,2,null,null,3,null,null,"
Test 6:
Input: Complete tree with nodes 1 to 7
Expected: "1,2,4,null,null,5,null,null,3,6,null,null,7,null,null,"
Test 7:
Input: Left-skewed tree
Expected: "1,2,3,null,null,null,null,"
Test 8:
Input: Right-skewed tree
Expected: "1,null,2,null,3,null,null,"
Test 9:
Input: Negative values
Expected: "-1,-2,null,null,-3,null,null,"
Test 10:
Input: Duplicate values
Expected: "1,1,null,null,1,null,null,"
========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand the Serialize and Deserialize problem.
[ ] I understand the difference between serialization and deserialization.
[ ] I understand why we need null markers.
[ ] I understand what a TreeNode represents.
[ ] I understand what the Codec class does.
[ ] I understand what Optional[TreeNode] means.
[ ] I understand what recursion means.
[ ] I understand how DFS works.
[ ] I understand preorder traversal.
[ ] I understand ROOT -> LEFT -> RIGHT.
[ ] I understand why we use a values list.
[ ] I understand why we use str(node.val).
[ ] I understand why we append "null".
[ ] I understand why we return when the node is None.
[ ] I understand why we process the left child first.
[ ] I understand why we process the right child second.
[ ] I understand how join() works.
[ ] I understand how split() works.
[ ] I understand why we use a comma separator.
[ ] I understand why the serialized string ends with a comma.
[ ] I understand how the index variable works.
[ ] I understand what nonlocal means.
[ ] I understand how int() converts strings into integers.
[ ] I understand how TreeNode() creates a new node.
[ ] I understand how root.left = dfs() works.
[ ] I understand how root.right = dfs() works.
[ ] I understand why deserialization follows preorder.
[ ] I understand how null markers preserve tree structure.
[ ] I understand why every serialized entry is processed once.
[ ] I understand why serialization takes O(N) time.
[ ] I understand why deserialization takes O(N) time.
[ ] I understand why recursion space depends on tree height.
[ ] I understand the recursive approach.
[ ] I understand the iterative approach.
[ ] I can explain why recursion is my main interview choice.
[ ] I can write both solutions without looking.
========================================================
"""
# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------
def build_tree(values):
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = [root]
    index = 1
    for node in queue:
        if index < len(values):
            if values[index] is not None:
                node.left = TreeNode(values[index])
                queue.append(node.left)
            index += 1
        if index < len(values):
            if values[index] is not None:
                node.right = TreeNode(values[index])
                queue.append(node.right)
            index += 1
    return root
def trees_are_equal(first, second):
    if first is None and second is None:
        return True
    if first is None or second is None:
        return False
    return (
        first.val == second.val
        and trees_are_equal(first.left, second.left)
        and trees_are_equal(first.right, second.right)
    )
codec = Codec()
test_cases = [
    ([], "null,"),
    ([1], "1,null,null,"),
    ([1, 2], "1,2,null,null,null,"),
    ([1, None, 2], "1,null,2,null,null,"),
    ([1, 2, 3], "1,2,null,null,3,null,null,"),
    ([1, 2, 3, 4, 5, 6, 7],
     "1,2,4,null,null,5,null,null,3,6,null,null,7,null,null,"),
    ([1, 2, None, 3], "1,2,3,null,null,null,null,"),
    ([1, None, 2, None, 3], "1,null,2,null,3,null,null,"),
    ([-1, -2, -3], "-1,-2,null,null,-3,null,null,"),
    ([1, 1, 1], "1,1,null,null,1,null,null,"),
    ([0], "0,null,null,")
]
passed = 0
print("SERIALIZE AND DESERIALIZE BINARY TREE - TEST RESULTS")
print("----------------------------------------------------")
for values, expected_serialized in test_cases:
    original_tree = build_tree(values)
    serialized = codec.serialize(original_tree)
    reconstructed_tree = codec.deserialize(serialized)
    serialization_correct = serialized == expected_serialized
    deserialization_correct = trees_are_equal(
        original_tree,
        reconstructed_tree
    )
    print("Input:", values)
    print("Expected:", expected_serialized)
    print("Actual:", serialized)
    print("Serialization:", "PASS" if serialization_correct else "FAIL")
    print("Deserialization:", "PASS" if deserialization_correct else "FAIL")
    if serialization_correct and deserialization_correct:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("----------------------------------------------------")
print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")
assert passed == len(test_cases), "Some tests failed!"
print("ALL TESTS PASSED SUCCESSFULLY!")
