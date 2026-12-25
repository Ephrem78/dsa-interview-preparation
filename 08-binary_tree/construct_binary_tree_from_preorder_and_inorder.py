
"""
========================================================
PROBLEM: CONSTRUCT BINARY TREE FROM PREORDER AND INORDER
TOPIC: BINARY TREE
APPROACH: RECURSION + HASH MAP
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given two integer arrays:
- preorder: The preorder traversal of a binary tree.
- inorder: The inorder traversal of the same binary tree.
Construct and return the original binary tree.
PREORDER TRAVERSAL:
Root -> Left -> Right
INORDER TRAVERSAL:
Left -> Root -> Right
The two traversal arrays contain the same unique values.
Our task is to reconstruct the original binary tree using
these two traversal arrays.
EXAMPLE 1:
Input:
preorder = [3, 9, 20, 15, 7]
inorder  = [9, 3, 15, 20, 7]
Output:
[3, 9, 20, None, None, 15, 7]
Explanation:
The constructed binary tree is:
             3
            / \
           9   20
              /  \
             15   7
EXAMPLE 2:
Input:
preorder = [-1]
inorder  = [-1]
Output:
[-1]
Explanation:
The tree contains only one node.
2. UNDERSTANDING THE PROBLEM
--------------------------------------------------------
We are given two different ways of visiting the same tree.
The first array is preorder.
Preorder always visits the root node first.
Example:
preorder = [3, 9, 20, 15, 7]
The first element is 3.
Therefore, 3 must be the root of our binary tree.
The second array is inorder.
Inorder visits nodes in this order:
Left -> Root -> Right
Example:
inorder = [9, 3, 15, 20, 7]
We find the root value 3 inside the inorder array.
Everything before 3 belongs to the left subtree.
Everything after 3 belongs to the right subtree.
Therefore:
Left subtree:
[9]
Root:
3
Right subtree:
[15, 20, 7]
We repeat the same process recursively to construct
the left and right subtrees.
IMPORTANT OBSERVATIONS:
1. The first element of preorder is always the current root.
2. The position of the root in inorder separates the
   left subtree from the right subtree.
3. We recursively construct the left subtree first.
4. We recursively construct the right subtree second.
5. Every node is processed exactly once.
3. APPROACH: RECURSION + HASH MAP
--------------------------------------------------------
We use two important variables:
A. preorder_index
B. inorder_index_map
A. PREORDER INDEX
--------------------------------------------------------
preorder_index tells us which element of preorder
should be used to create the next root node.
Initially:
preorder_index = 0
For our example:
preorder = [3, 9, 20, 15, 7]
The first root is:
preorder[0] = 3
After using 3, we increase the index.
preorder_index = 1
The next root will be:
preorder[1] = 9
We continue increasing this index as we construct
the tree.
B. INORDER INDEX MAP
--------------------------------------------------------
We create a dictionary that stores each value and
its position inside the inorder array.
Example:
inorder = [9, 3, 15, 20, 7]
The dictionary becomes:
{
    9: 0,
    3: 1,
    15: 2,
    20: 3,
    7: 4
}
Why do we need this dictionary?
When we select a root from preorder, we need to find
its position in inorder.
The position separates the left and right subtrees.
Using a dictionary, we can find this position in
O(1) average time.
Without a dictionary, searching the inorder array
repeatedly could take O(N) time.
C. RECURSIVE FUNCTION
--------------------------------------------------------
We create a recursive function:
array_to_tree(preorder, left, right)
The parameters mean:
preorder:
The original preorder array.
left:
The starting index of the current inorder section.
right:
The ending index of the current inorder section.
The function performs the following operations:
STEP 1:
Check whether left > right.
If true, there are no elements in this section.
Return None.
STEP 2:
Get the next root value from preorder.
root_value = preorder[preorder_index]
STEP 3:
Increase preorder_index.
preorder_index += 1
STEP 4:
Create a new TreeNode using root_value.
STEP 5:
Find the root position inside inorder.
middle = inorder_index_map[root_value]
STEP 6:
Recursively construct the left subtree.
root.left = array_to_tree(
    preorder,
    left,
    middle - 1
)
STEP 7:
Recursively construct the right subtree.
root.right = array_to_tree(
    preorder,
    middle + 1,
    right
)
STEP 8:
Return the constructed root node.
4. COMPLETE PYTHON SOLUTION
--------------------------------------------------------
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(self, preorder, inorder):
        self.preorder_index = 0
        self.inorder_index_map = {}
        for i in range(len(inorder)):
            self.inorder_index_map[inorder[i]] = i
        return self.array_to_tree(preorder, 0, len(preorder) - 1)

    def array_to_tree(self, preorder, left, right):
        if left > right:
            return None
        root_value = preorder[self.preorder_index]
        self.preorder_index += 1
        root = TreeNode(root_value)
        middle = self.inorder_index_map[root_value]
        root.left = self.array_to_tree(preorder, left, middle - 1)
        root.right = self.array_to_tree(preorder, middle + 1, right)
        return root


"""
5. LINE-BY-LINE CODE EXPLANATION
--------------------------------------------------------
A. TREE NODE CLASS
--------------------------------------------------------
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
This class represents one node in the binary tree.
Each node contains three attributes:
1. val:
   Stores the node's value.
2. left:
   Stores a reference to the left child.
3. right:
   Stores a reference to the right child.
Example:
root = TreeNode(3)
The node contains:
root.val   = 3
root.left  = None
root.right = None
At the beginning, the node has no children.
We connect its children later during recursion.
B. BUILD TREE FUNCTION
--------------------------------------------------------
def buildTree(self, preorder, inorder):
This is the main function called by LeetCode.
It receives both traversal arrays.
self.preorder_index = 0
We create an index that tracks our current position
inside the preorder array.
We start at index 0 because preorder begins with
the root node.
self.inorder_index_map = {}
We create an empty dictionary.
This dictionary will store:
Node value -> Position in inorder
for i in range(len(inorder)):
    self.inorder_index_map[inorder[i]] = i
We visit every element in inorder.
For each element:
- The element becomes the dictionary key.
- Its position becomes the dictionary value.
Example:
inorder = [9, 3, 15, 20, 7]
Dictionary:
{
    9: 0,
    3: 1,
    15: 2,
    20: 3,
    7: 4
}
return self.array_to_tree(
    preorder,
    0,
    len(preorder) - 1
)
We call the recursive function.
The initial boundaries are:
left = 0
right = 4
These boundaries represent the entire inorder array.
We start constructing the complete binary tree.
C. RECURSIVE FUNCTION
--------------------------------------------------------
def array_to_tree(self, preorder, left, right):
This function constructs a subtree using the current
section of the inorder array.
if left > right:
    return None
BASE CASE:
This is the stopping condition of recursion.
If left becomes greater than right, the current
inorder section contains no elements.
Therefore, there is no node to create.
We return None.
root_value = preorder[self.preorder_index]
We select the next root value from preorder.
Remember:
Preorder = Root -> Left -> Right
Therefore, the next unused preorder element is
always the root of the current subtree.
self.preorder_index += 1
After selecting the root value, we move to the
next preorder element.
This ensures that we never use the same preorder
element twice.
root = TreeNode(root_value)
We create a new binary tree node.
For example:
root_value = 3
This creates:
TreeNode(3)
middle = self.inorder_index_map[root_value]
We find the root's position in the inorder array.
For example:
inorder = [9, 3, 15, 20, 7]
root_value = 3
middle = 1
This position separates the left and right subtrees.
LEFT SUBTREE:
root.left = self.array_to_tree(
    preorder,
    left,
    middle - 1
)
Everything before the root in inorder belongs
to the left subtree.
The left subtree boundaries are:
left = 0
middle - 1 = 0
Therefore, we recursively construct:
inorder[0:1] = [9]
RIGHT SUBTREE:
root.right = self.array_to_tree(
    preorder,
    middle + 1,
    right
)
Everything after the root in inorder belongs
to the right subtree.
The right subtree boundaries are:
middle + 1 = 2
right = 4
Therefore, we recursively construct:
inorder[2:5] = [15, 20, 7]
return root
After constructing both subtrees, we return
the current root.
This allows the parent recursive call to connect
the completed subtree to its left or right child.
IMPORTANT:
We construct the left subtree before the right subtree.
This matches preorder traversal:
Root -> Left -> Right
6. COMPLETE DRY RUN
--------------------------------------------------------
INPUT:
preorder = [3, 9, 20, 15, 7]
inorder  = [9, 3, 15, 20, 7]
INITIALIZATION:
preorder_index = 0
inorder_index_map = {
    9: 0,
    3: 1,
    15: 2,
    20: 3,
    7: 4
}
INITIAL FUNCTION CALL:
array_to_tree(preorder, 0, 4)
STEP 1: CREATE ROOT 3
--------------------------------------------------------
Current boundaries:
left = 0
right = 4
Check:
left > right
0 > 4 = False
We continue.
Get the next preorder value:
root_value = preorder[0]
root_value = 3
Increase index:
preorder_index = 1
Create node:
root = TreeNode(3)
Find its inorder position:
middle = inorder_index_map[3]
middle = 1
Inorder:
[9, 3, 15, 20, 7]
     ^
   Root 3
Left subtree boundaries:
left = 0
right = 0
Right subtree boundaries:
left = 2
right = 4
Now construct the left subtree first.
STEP 2: CREATE LEFT CHILD 9
--------------------------------------------------------
Function call:
array_to_tree(preorder, 0, 0)
Current boundaries:
left = 0
right = 0
Check:
0 > 0 = False
Get the next preorder value:
root_value = preorder[1]
root_value = 9
Increase index:
preorder_index = 2
Create node:
root = TreeNode(9)
Find inorder position:
middle = inorder_index_map[9]
middle = 0
Now construct its left subtree.
Left boundaries:
left = 0
right = -1
Function call:
array_to_tree(preorder, 0, -1)
BASE CASE:
0 > -1 = True
Return None.
Therefore:
root.left = None
Now construct its right subtree.
Right boundaries:
left = 1
right = 0
Function call:
array_to_tree(preorder, 1, 0)
BASE CASE:
1 > 0 = True
Return None.
Therefore:
root.right = None
Return TreeNode(9).
The original root 3 receives:
root.left = TreeNode(9)
Current tree:
       3
      /
     9
STEP 3: CREATE RIGHT CHILD 20
--------------------------------------------------------
We return to the original function call.
Now the recursive function constructs the right subtree.
Function call:
array_to_tree(preorder, 2, 4)
Current boundaries:
left = 2
right = 4
Check:
2 > 4 = False
Get the next preorder value:
root_value = preorder[2]
root_value = 20
Increase index:
preorder_index = 3
Create node:
root = TreeNode(20)
Find inorder position:
middle = inorder_index_map[20]
middle = 3
Inorder:
[9, 3, 15, 20, 7]
              ^
            Root 20
Left subtree boundaries:
left = 2
right = 2
Right subtree boundaries:
left = 4
right = 4
Construct the left subtree first.
STEP 4: CREATE LEFT CHILD 15 OF NODE 20
--------------------------------------------------------
Function call:
array_to_tree(preorder, 2, 2)
Current boundaries:
left = 2
right = 2
Check:
2 > 2 = False
Get the next preorder value:
root_value = preorder[3]
root_value = 15
Increase index:
preorder_index = 4
Create node:
root = TreeNode(15)
Find inorder position:
middle = inorder_index_map[15]
middle = 2
Construct its left subtree:
array_to_tree(preorder, 2, 1)
BASE CASE:
2 > 1 = True
Return None.
Therefore:
root.left = None
Construct its right subtree:
array_to_tree(preorder, 3, 2)
BASE CASE:
3 > 2 = True
Return None.
Therefore:
root.right = None
Return TreeNode(15).
The node 20 receives:
root.left = TreeNode(15)
Current tree:
       3
      / \
     9   20
        /
       15
STEP 5: CREATE RIGHT CHILD 7 OF NODE 20
--------------------------------------------------------
We return to the recursive call for node 20.
Now construct its right subtree.
Function call:
array_to_tree(preorder, 4, 4)
Current boundaries:
left = 4
right = 4
Check:
4 > 4 = False
Get the next preorder value:
root_value = preorder[4]
root_value = 7
Increase index:
preorder_index = 5
Create node:
root = TreeNode(7)
Find inorder position:
middle = inorder_index_map[7]
middle = 4
Construct its left subtree:
array_to_tree(preorder, 4, 3)
BASE CASE:
4 > 3 = True
Return None.
Therefore:
root.left = None
Construct its right subtree:
array_to_tree(preorder, 5, 4)
BASE CASE:
5 > 4 = True
Return None.
Therefore:
root.right = None
Return TreeNode(7).
The node 20 receives:
root.right = TreeNode(7)
Current tree:
       3
      / \
     9   20
        /  \
       15   7
STEP 6: COMPLETE THE TREE
--------------------------------------------------------
Node 20 has now received both children.
The recursive function returns TreeNode(20).
The original root 3 receives:
root.right = TreeNode(20)
Both subtrees of node 3 are now complete.
Finally, the original function returns TreeNode(3).
FINAL BINARY TREE:
             3
            / \
           9   20
              /  \
             15   7
FINAL PREORDER INDEX:
preorder_index = 5
All five preorder elements have been processed.
FINAL OUTPUT:
[3, 9, 20, None, None, 15, 7]
7. RECURSIVE FUNCTION CALL FLOW
--------------------------------------------------------
The complete recursive execution follows this order:
1. array_to_tree(0, 4) -> Creates 3
2. array_to_tree(0, 0) -> Creates 9
3. array_to_tree(0, -1) -> Returns None
4. array_to_tree(1, 0) -> Returns None
5. array_to_tree(2, 4) -> Creates 20
6. array_to_tree(2, 2) -> Creates 15
7. array_to_tree(2, 1) -> Returns None
8. array_to_tree(3, 2) -> Returns None
9. array_to_tree(4, 4) -> Creates 7
10. array_to_tree(4, 3) -> Returns None
11. array_to_tree(5, 4) -> Returns None
After these calls return, the tree is completely
constructed.
IMPORTANT:
The preorder index moves forward only when a node
is created.
It does not move when the base case returns None.
8. WHY THIS APPROACH WORKS
--------------------------------------------------------
This algorithm works because preorder and inorder
provide complementary information.
PREORDER tells us:
Which node must be created next.
INORDER tells us:
Which nodes belong to the left and right subtrees.
The hashmap allows us to locate each root position
quickly.
The recursive function then constructs smaller
subtrees using the same logic.
Every node is created once.
Every inorder position is looked up once.
Therefore, the algorithm efficiently reconstructs
the original binary tree.
9. TIME AND SPACE COMPLEXITY
--------------------------------------------------------
Let N represent the number of nodes in the tree.
A. TIME COMPLEXITY: O(N)
--------------------------------------------------------
There are three important operations.
1. Creating the hashmap:
We visit every element in inorder once.
Time: O(N)
2. Creating tree nodes:
Every node is created exactly once.
Time: O(N)
3. Finding root positions:
We use a hashmap.
Average lookup time: O(1)
We perform N lookups.
Total lookup time: O(N)
Therefore:
O(N) + O(N) + O(N) = O(N)
FINAL TIME COMPLEXITY:
O(N)
B. SPACE COMPLEXITY: O(N)
--------------------------------------------------------
There are three sources of additional memory.
1. Hashmap:
The hashmap stores N elements.
Space: O(N)
2. Recursive call stack:
In the worst case, the tree can be completely
skewed.
The recursion depth can reach N.
Space: O(N)
3. Constructed binary tree:
The returned tree contains N nodes.
Space: O(N)
The constructed tree is the required output.
When discussing auxiliary space, we exclude the
output tree.
Therefore:
Auxiliary space:
O(N) for the hashmap and recursion stack.
Total space including the output tree:
O(N).
10. EDGE CASES
--------------------------------------------------------
CASE 1: EMPTY TREE
preorder = []
inorder = []
Expected:
None
Explanation:
The initial boundaries are:
left = 0
right = -1
The base case returns None.
CASE 2: SINGLE NODE
preorder = [1]
inorder = [1]
Expected:
[1]
Explanation:
Only one node is created.
CASE 3: COMPLETELY LEFT-SKEWED TREE
preorder = [3, 2, 1]
inorder = [1, 2, 3]
Expected:
[3, 2, None, 1]
Explanation:
Every node becomes the left child of its parent.
CASE 4: COMPLETELY RIGHT-SKEWED TREE
preorder = [1, 2, 3]
inorder = [1, 2, 3]
Expected:
[1, None, 2, None, 3]
Explanation:
Every node becomes the right child of its parent.
CASE 5: BALANCED TREE
preorder = [1, 2, 3]
inorder = [2, 1, 3]
Expected:
[1, 2, 3]
Explanation:
Node 1 is the root.
Node 2 is its left child.
Node 3 is its right child.
IMPORTANT LIMITATION:
This solution assumes that all node values are unique.
If duplicate values exist, a simple value-to-index
hashmap cannot uniquely identify the correct root
position.
11. OWN TEST CASES
--------------------------------------------------------
TEST 1:
preorder = [3, 9, 20, 15, 7]
inorder  = [9, 3, 15, 20, 7]
Expected:
[3, 9, 20, None, None, 15, 7]
TEST 2:
preorder = [-1]
inorder  = [-1]
Expected:
[-1]
TEST 3:
preorder = []
inorder = []
Expected:
[]
TEST 4:
preorder = [1, 2, 3]
inorder  = [1, 2, 3]
Expected:
[1, None, 2, None, 3]
TEST 5:
preorder = [3, 2, 1]
inorder  = [1, 2, 3]
Expected:
[3, 2, None, 1]
TEST 6:
preorder = [1, 2, 3]
inorder  = [2, 1, 3]
Expected:
[1, 2, 3]
TEST 7:
preorder = [1, 2, 4, 5, 3, 6, 7]
inorder  = [4, 2, 5, 1, 6, 3, 7]
Expected:
[1, 2, 3, 4, 5, 6, 7]
TEST 8:
preorder = [5, 3, 2, 4, 8, 7, 9]
inorder  = [2, 3, 4, 5, 7, 8, 9]
Expected:
[5, 3, 8, 2, 4, 7, 9]
TEST 9:
preorder = [10, 5, 1, 7, 40, 50]
inorder  = [1, 5, 7, 10, 40, 50]
Expected:
[10, 5, 40, 1, 7, None, 50]
TEST 10:
preorder = [8, 4, 2, 6, 12, 10, 14]
inorder  = [2, 4, 6, 8, 10, 12, 14]
Expected:
[8, 4, 12, 2, 6, 10, 14]
12. LEARNING CHECKLIST
--------------------------------------------------------
Before considering this problem complete, make sure
you understand the following concepts.
PREORDER AND INORDER:
[ ] I understand preorder traversal.
[ ] I understand inorder traversal.
[ ] I understand why preorder identifies the root.
[ ] I understand how inorder separates subtrees.
HASH MAP:
[ ] I understand why we create a dictionary.
[ ] I understand how values map to inorder indices.
[ ] I understand why hashmap lookup takes O(1) average time.
RECURSION:
[ ] I understand the recursive function parameters.
[ ] I understand the left > right base case.
[ ] I understand how preorder_index moves forward.
[ ] I understand how the left subtree is constructed.
[ ] I understand how the right subtree is constructed.
[ ] I understand why we return the root node.
TREE CONSTRUCTION:
[ ] I understand how TreeNode objects are created.
[ ] I understand how root.left is connected.
[ ] I understand how root.right is connected.
[ ] I can trace the complete recursive execution.
COMPLEXITY:
[ ] I understand why time complexity is O(N).
[ ] I understand why auxiliary space complexity is O(N).
[ ] I understand the worst-case recursion depth.
IMPLEMENTATION:
[ ] I can implement this solution without looking at the code.
[ ] I can solve the problem using the recursive approach.
[ ] I can explain the solution during an interview.
13. RUNNABLE TESTING BLOCK
--------------------------------------------------------
This section allows you to test the solution directly
in VS Code.
The build_tree function converts a Python list into
a binary tree.
The tree_to_array function converts the constructed
binary tree into LeetCode-style level-order output.
The test runner compares the actual output with the
expected output.
IMPORTANT:
LeetCode uses level-order serialization and removes
unnecessary trailing None values.
Example:
[3, 9, 20, None, None, 15, 7]
This represents:
       3
      / \
     9   20
        /  \
       15   7
"""
from collections import deque


def build_tree(values):
    if not values:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    index = 1
    while queue and index < len(values):
        current = queue.popleft()
        if index < len(values):
            if values[index] is not None:
                current.left = TreeNode(values[index])
                queue.append(current.left)
            index += 1
        if index < len(values):
            if values[index] is not None:
                current.right = TreeNode(values[index])
                queue.append(current.right)
            index += 1
    return root


def tree_to_array(root):
    if root is None:
        return []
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
    while result and result[-1] is None:
        result.pop()
    return result


def run_tests():
    test_cases = [
        ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7],
         [3, 9, 20, None, None, 15, 7]),
        ([-1], [-1], [-1]),
        ([], [], []),
        ([1, 2, 3], [1, 2, 3],
         [1, None, 2, None, 3]),
        ([3, 2, 1], [1, 2, 3],
         [3, 2, None, 1]),
        ([1, 2, 3], [2, 1, 3],
         [1, 2, 3]),
        ([1, 2, 4, 5, 3, 6, 7],
         [4, 2, 5, 1, 6, 3, 7],
         [1, 2, 3, 4, 5, 6, 7]),
        ([5, 3, 2, 4, 8, 7, 9],
         [2, 3, 4, 5, 7, 8, 9],
         [5, 3, 8, 2, 4, 7, 9]),
        ([10, 5, 1, 7, 40, 50],
         [1, 5, 7, 10, 40, 50],
         [10, 5, 40, 1, 7, None, 50]),
        ([8, 4, 2, 6, 12, 10, 14],
         [2, 4, 6, 8, 10, 12, 14],
         [8, 4, 12, 2, 6, 10, 14])
    ]
    passed = 0
    print("\n==============================================")
    print("CONSTRUCT BINARY TREE FROM PREORDER AND INORDER")
    print("==============================================")
    for i, (preorder, inorder, expected) in enumerate(test_cases, 1):
        solution = Solution()
        root = solution.buildTree(preorder, inorder)
        actual = tree_to_array(root)
        status = "PASS" if actual == expected else "FAIL"
        print("\n----------------------------------------------")
        print(f"TEST CASE {i}")
        print("----------------------------------------------")
        print(f"Preorder: {preorder}")
        print(f"Inorder:  {inorder}")
        print(f"Expected: {expected}")
        print(f"Actual:   {actual}")
        print(f"Status:   {status}")
        if status == "PASS":
            passed += 1
    print("\n==============================================")
    print(f"FINAL RESULT: {passed} / {len(test_cases)} TESTS PASSED")
    print("==============================================")


if __name__ == "__main__":
    run_tests()
