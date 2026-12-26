
"""
========================================================
PROBLEM: BINARY TREE MAXIMUM PATH SUM
TOPIC: BINARY TREE
APPROACH: RECURSION + DEPTH-FIRST SEARCH (DFS)
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given the root of a binary tree:
Return the maximum path sum of any non-empty path.

What is a path?
A path is a sequence of connected nodes in a binary tree.
Every two neighboring nodes in the path must have an edge connecting them.
IMPORTANT:
1. A path can start at any node.
2. A path can end at any node.
3. A path does NOT need to pass through the root.
4. A node can appear only once in a path.
5. A path must contain at least one node.
The path sum is the sum of all node values in that path.
In simple words:
Find the connected path containing the largest possible sum of node values.
IMPORTANT:
A binary tree can contain negative values.
We must handle negative values correctly.
EXAMPLE:
       1
      / \
     2   3
Possible maximum path:
2 -> 1 -> 3
Path sum:
2 + 1 + 3 = 6
Therefore:
Maximum path sum = 6

2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
root = [1, 2, 3]
Output:
6
Explanation:
The tree looks like:
       1
      / \
     2   3
The maximum path is:
2 -> 1 -> 3
Path sum:
2 + 1 + 3 = 6
Therefore:
Maximum path sum = 6

Example 2:
Input:
root = [-10, 9, 20, None, None, 15, 7]
Output:
42
Explanation:
The tree looks like:
       -10
       / \
      9   20
         /  \
        15   7
The maximum path is:
15 -> 20 -> 7
Path sum:
15 + 20 + 7 = 42
We do not include -10 because it would decrease the sum.
Therefore:
Maximum path sum = 42

Example 3:
Input:
root = [-3]
Output:
-3
Explanation:
There is only one node.
The path contains that node.
Path sum:
-3
Therefore:
Maximum path sum = -3

3. MY APPROACH: RECURSION + DEPTH-FIRST SEARCH
--------------------------------------------------------
I use two main things:
1. RECURSION
2. DEPTH-FIRST SEARCH (DFS)
I also use one important variable:
maxSum
It stores the maximum path sum found so far.

MY STEPS:
1. Create maxSum and initialize it to negative infinity.
2. Create a recursive function called maxGain().
3. If the current node is None, return 0.
4. Recursively calculate the maximum gain from the left child.
5. Recursively calculate the maximum gain from the right child.
6. Ignore negative gains by comparing each gain with zero.
7. Calculate the maximum path passing through the current node:
   a. Current node value.
   b. Left maximum gain.
   c. Right maximum gain.
8. Update maxSum if this path has a larger sum.
9. Return the current node value plus the larger of the left and right gains.
10. Call maxGain() using the root node.
11. Return maxSum.

IMPORTANT:
There are TWO different calculations in this algorithm.
CALCULATION 1: MAXIMUM PATH THROUGH THE CURRENT NODE
node.val + leftGain + rightGain
This calculation can use BOTH children.
It updates the global maximum path sum.
CALCULATION 2: MAXIMUM GAIN RETURNED TO THE PARENT
node.val + max(leftGain, rightGain)
This calculation can use ONLY ONE child.
WHY?
Because a path that continues to the parent cannot split into two directions.
A path must remain a single connected line.
This is the most important idea in this problem.

4. PYTHON SOLUTION
--------------------------------------------------------
"""
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # Store the maximum path sum found so far
        self.maxSum = float("-inf")
        # Calculate the maximum gain from a given node
        def maxGain(node):
            # Return zero when the node is empty
            if node is None:
                return 0
            # Calculate the maximum gain from the left subtree
            leftGain = max(maxGain(node.left), 0)
            # Calculate the maximum gain from the right subtree
            rightGain = max(maxGain(node.right), 0)
            # Calculate the maximum path passing through the current node
            priceNewPath = node.val + leftGain + rightGain
            # Update the maximum path sum
            self.maxSum = max(self.maxSum, priceNewPath)
            # Return the maximum gain that can extend to the parent
            return node.val + max(leftGain, rightGain)
        # Start the recursive calculation from the root
        maxGain(root)
        # Return the maximum path sum
        return self.maxSum
"""
IMPORTANT:
The code above uses Optional and TreeNode.
For a standalone Python file, include these imports and the TreeNode class before Solution.
"""
from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
""""
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
class Solution:
Creates a class called Solution.
LeetCode commonly uses this class structure.
def maxPathSum(self, root: Optional[TreeNode]) -> int:
Creates a function called maxPathSum.
self:
Refers to the current object of the class.
root:
The root node of the binary tree.
Optional[TreeNode]:
Means root can contain a TreeNode or None.
-> int:
Means the function returns an integer.

A. INITIALIZE THE MAXIMUM PATH SUM
--------------------------------------------------------
self.maxSum = float("-inf")
Creates a variable called maxSum.
It stores the largest path sum found so far.
Why do we use negative infinity?
Because the tree can contain negative values.
Example:
root = [-3]
The correct answer is:
-3
If we initialized maxSum to zero:
maxSum = 0
We would incorrectly return zero.
But a path must contain at least one node.
Therefore:
maxSum = float("-inf")
ensures that even a path containing only negative values can update maxSum.
IMPORTANT:
self.maxSum is an instance variable.
This allows the nested recursive function maxGain() to update it.

B. CREATE THE RECURSIVE FUNCTION
--------------------------------------------------------
def maxGain(node):
Creates a helper function called maxGain.
Its job is to calculate the maximum gain that can be obtained from a node and returned to its parent.
A gain means:
The maximum sum of a downward path starting at the current node.
IMPORTANT:
The returned path can continue through only one child.
Example:
       10
      /  \
     5    8
The maximum gain returned from node 10 is:
10 + max(5, 8)
= 18
We cannot return:
10 + 5 + 8
because that path splits into two directions.
However, we can use both children when updating the global maximum path sum.

C. BASE CASE: CHECK FOR AN EMPTY NODE
--------------------------------------------------------
if node is None:
    return 0
This is the base case of recursion.
It checks whether the current node is empty.
If there is no node:
Return zero.
Why zero?
Because an empty subtree contributes nothing to the path sum.
Example:
       5
      /
     None
The left child is None.
Therefore:
maxGain(None) = 0
This also prevents recursion from continuing beyond a leaf node.
IMPORTANT:
The base case does not update maxSum.
Only real tree nodes can form a non-empty path.

D. CALCULATE THE LEFT MAXIMUM GAIN
--------------------------------------------------------
leftGain = max(maxGain(node.left), 0)
This line recursively calculates the maximum gain from the left child.
Let's understand the two parts.
PART 1:
maxGain(node.left)
Calls the same function on the left child.
It explores the left subtree.
PART 2:
max(..., 0)
Compares the returned gain with zero.
It keeps whichever value is larger.
WHY DO WE COMPARE WITH ZERO?
Because a negative path makes our total sum smaller.
We should ignore a negative contribution.
Example:
       10
      /
    -5
The left gain is:
-5
But adding -5 to 10 would decrease the path sum.
Therefore:
leftGain = max(-5, 0)
leftGain = 0
We ignore the negative contribution.
ANOTHER EXAMPLE:
       10
      /
      5
The left gain is:
5
Therefore:
leftGain = max(5, 0)
leftGain = 5
We keep the positive contribution.
IMPORTANT:
We do not delete the negative node from the tree.
We simply choose not to include its contribution in the current path.

E. CALCULATE THE RIGHT MAXIMUM GAIN
--------------------------------------------------------
rightGain = max(maxGain(node.right), 0)
This works exactly like the leftGain calculation.
It recursively calculates the maximum gain from the right child.
Then it compares that gain with zero.
Example:
       10
         \
          8
The right gain is:
8
Therefore:
rightGain = max(8, 0)
rightGain = 8
If the right gain were -4:
rightGain = max(-4, 0)
rightGain = 0
We ignore the negative contribution.
IMPORTANT:
We calculate both leftGain and rightGain before calculating the current node's complete path.

F. CALCULATE THE MAXIMUM PATH THROUGH THE CURRENT NODE
--------------------------------------------------------
priceNewPath = node.val + leftGain + rightGain
THIS IS THE MOST IMPORTANT LINE FOR FINDING THE ANSWER.
It calculates a path that passes through the current node.
It can include:
1. The current node.
2. The maximum left gain.
3. The maximum right gain.
Example:
       10
      /  \
     5    8
leftGain = 5
rightGain = 8
node.val = 10
Therefore:
priceNewPath = 10 + 5 + 8
priceNewPath = 23
The path is:
5 -> 10 -> 8
Path sum:
23
IMPORTANT:
This path can use BOTH children.
It is allowed because the path starts at the left child, passes through the current node, and ends at the right child.
It does not branch into multiple paths.
It is one connected path.

G. UPDATE THE GLOBAL MAXIMUM PATH SUM
--------------------------------------------------------
self.maxSum = max(self.maxSum, priceNewPath)
Python's max() function returns the larger value.
We compare:
1. The maximum path sum already found.
2. The new path passing through the current node.
Example:
self.maxSum = 15
priceNewPath = 23
Therefore:
self.maxSum = max(15, 23)
self.maxSum = 23
ANOTHER EXAMPLE:
self.maxSum = 23
priceNewPath = 12
Therefore:
self.maxSum = max(23, 12)
self.maxSum = 23
We keep the largest path sum.
WHY DO WE UPDATE maxSum AT EVERY NODE?
Because the maximum path does not need to pass through the root.
Example:
       -10
       / \
      9   20
         /  \
        15   7
The best path is:
15 -> 20 -> 7
Its sum is:
42
The root node -10 is not part of this path.
Therefore, we must check paths passing through every node.

H. RETURN THE MAXIMUM GAIN TO THE PARENT
--------------------------------------------------------
return node.val + max(leftGain, rightGain)
THIS IS THE SECOND MOST IMPORTANT LINE.
It calculates the maximum gain that the current node can return to its parent.
We select only ONE child.
Why?
Because the parent may connect to the current node.
If we returned both children:
node.val + leftGain + rightGain
the resulting path would branch into two directions.
A valid path cannot branch.
Example:
       10
      /  \
     5    8
leftGain = 5
rightGain = 8
The function returns:
10 + max(5, 8)
= 18
It does NOT return:
10 + 5 + 8
= 23
Why?
Because the parent can extend the path through node 10 in only one direction.
IMPORTANT:
The value 23 can still update self.maxSum.
But only 18 can be returned to the parent.

I. START THE RECURSION
--------------------------------------------------------
maxGain(root)
Calls the recursive function starting from the root.
The function explores the entire tree using DFS.
DFS means:
DEPTH-FIRST SEARCH.
It explores a subtree before moving back to its parent.
The recursive order is:
1. Explore the left subtree.
2. Explore the right subtree.
3. Process the current node.
This is a postorder traversal.
WHY POSTORDER?
Because we need the children's maximum gains before calculating the current node's gain.

J. RETURN THE FINAL ANSWER
--------------------------------------------------------
return self.maxSum
After maxGain(root) finishes:
Every node has been processed.
Every possible path centered at a node has been considered.
self.maxSum contains the largest path sum.
Therefore:
return self.maxSum

6. COMPLETE DRY RUN
--------------------------------------------------------
Input:
root = [-10, 9, 20, None, None, 15, 7]
TREE:
       -10
       / \
      9   20
         /  \
        15   7

INITIAL STATE:
self.maxSum = -infinity

IMPORTANT:
Recursion first explores the left subtree.
Then it explores the right subtree.
Finally, it processes the current node.

STEP 1: VISIT NODE 9
--------------------------------------------------------
Node:
9
Left child:
None
Right child:
None
Calculate left gain:
leftGain = max(0, 0)
leftGain = 0
Calculate right gain:
rightGain = max(0, 0)
rightGain = 0
Calculate the path through node 9:
priceNewPath = 9 + 0 + 0
priceNewPath = 9
Update maxSum:
maxSum = max(-infinity, 9)
maxSum = 9
Return gain:
return 9 + max(0, 0)
return 9
Node 9 returns:
9

STEP 2: VISIT NODE 15
--------------------------------------------------------
Node:
15
Left child:
None
Right child:
None
Calculate left gain:
leftGain = 0
Calculate right gain:
rightGain = 0
Calculate the path:
priceNewPath = 15 + 0 + 0
priceNewPath = 15
Update maxSum:
maxSum = max(9, 15)
maxSum = 15
Return gain:
return 15 + max(0, 0)
return 15
Node 15 returns:
15

STEP 3: VISIT NODE 7
--------------------------------------------------------
Node:
7
Left child:
None
Right child:
None
Calculate left gain:
leftGain = 0
Calculate right gain:
rightGain = 0
Calculate the path:
priceNewPath = 7 + 0 + 0
priceNewPath = 7
Update maxSum:
maxSum = max(15, 7)
maxSum = 15
Return gain:
return 7 + max(0, 0)
return 7
Node 7 returns:
7

STEP 4: VISIT NODE 20
--------------------------------------------------------
Node:
20
Left child:
15
Right child:
7
The recursive calls have already calculated:
Left gain = 15
Right gain = 7
Calculate the path through node 20:
priceNewPath = 20 + 15 + 7
priceNewPath = 42
Update maxSum:
maxSum = max(15, 42)
maxSum = 42
Return gain:
return 20 + max(15, 7)
return 20 + 15
return 35
Node 20 returns:
35
IMPORTANT:
The complete path through node 20 is:
15 -> 20 -> 7
Its sum is 42.
But the function returns only 35.
Why?
Because the parent node -10 can extend the path through node 20 in only one direction.
It cannot use both 15 and 7.

STEP 5: VISIT NODE -10
--------------------------------------------------------
Node:
-10
Left child:
9
Right child:
20
The recursive calls have already calculated:
Left gain = 9
Right gain = 35
Calculate the path through node -10:
priceNewPath = -10 + 9 + 35
priceNewPath = 34
Update maxSum:
maxSum = max(42, 34)
maxSum = 42
Return gain:
return -10 + max(9, 35)
return -10 + 35
return 25
Node -10 returns:
25
IMPORTANT:
The path through the root has sum 34.
But the path through node 20 has sum 42.
Therefore, the maximum path does not need to pass through the root.

FINAL RESULT:
self.maxSum = 42
Maximum path:
15 -> 20 -> 7
Maximum path sum = 42

7. WHY DO WE NEED TWO DIFFERENT CALCULATIONS?
--------------------------------------------------------
This is the most important concept in this problem.
We have two different purposes.
PURPOSE 1:
Find the maximum path that passes through the current node.
Code:
priceNewPath = node.val + leftGain + rightGain
This can use:
Current node + left child + right child.
PURPOSE 2:
Return the maximum gain to the parent.
Code:
return node.val + max(leftGain, rightGain)
This can use:
Current node + LEFT child
OR
Current node + RIGHT child.
It cannot use both children.
WHY?
Imagine that a parent wants to connect to the current node.
The path would look like:
Parent -> Current -> Left child
OR
Parent -> Current -> Right child
It cannot look like:
          Left child
              |
Parent -> Current -> Right child
because the current node would have three connections in the path.
A simple path cannot branch.
REMEMBER:
GLOBAL ANSWER = BOTH CHILDREN.
RETURNED GAIN = ONE CHILD ONLY.

8. WHY DO WE USE max(gain, 0)?
--------------------------------------------------------
We use:
leftGain = max(maxGain(node.left), 0)
rightGain = max(maxGain(node.right), 0)
Because negative contributions decrease the path sum.
Example:
       10
      /
    -5
If we include -5:
10 + (-5) = 5
If we ignore -5:
10 + 0 = 10
Therefore, ignoring the negative gain is better.
ANOTHER EXAMPLE:
       -10
       / \
      -5  -3
All node values are negative.
We ignore the negative child gains.
At node -10:
leftGain = 0
rightGain = 0
priceNewPath = -10
At node -5:
priceNewPath = -5
At node -3:
priceNewPath = -3
The maximum is:
-3
IMPORTANT:
We cannot return zero as the final answer.
The path must contain at least one node.
That is why maxSum starts at negative infinity and is updated using actual nodes.

9. TIME COMPLEXITY
--------------------------------------------------------
O(N)
Where:
N = Number of nodes in the binary tree.
Every node is visited exactly once.
For each node, we perform:
1. One recursive call for the left child.
2. One recursive call for the right child.
3. One maximum gain calculation.
4. One maximum path calculation.
5. One update of maxSum.
Each of these operations takes constant time.
Therefore:
Total work is proportional to the number of nodes.
TIME COMPLEXITY = O(N)
IMPORTANT:
Although the function calls itself recursively, it does not repeatedly process the same node.
Every node is processed once.
Therefore, the time complexity is not O(N²).

10. SPACE COMPLEXITY
--------------------------------------------------------
O(H)
Where:
H = Height of the binary tree.
The recursive function uses the call stack.
Each recursive call must wait for its child calls to finish.
The maximum number of active recursive calls depends on the tree height.
CASE 1: BALANCED BINARY TREE
Example:
          1
        /   \
       2     3
      / \   / \
     4   5 6   7
The height is approximately:
O(log N)
Recursive stack space:
O(log N)
CASE 2: SKEWED BINARY TREE
Example:
    1
     \
      2
       \
        3
         \
          4
The height can be:
O(N)
Recursive stack space:
O(N)
TOTAL SPACE COMPLEXITY:
O(H)
In the worst case:
H = N
Therefore:
WORST-CASE SPACE COMPLEXITY = O(N)
IMPORTANT:
The algorithm does not create another data structure containing all the tree nodes.
The main extra memory comes from the recursion call stack.

11. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: ONE POSITIVE NODE
Input:
root = [5]
Expected:
5
Reason:
There is only one node.
Maximum path sum = 5

EDGE CASE 2: ONE NEGATIVE NODE
Input:
root = [-3]
Expected:
-3
Reason:
A path must contain at least one node.
We cannot return zero.
Maximum path sum = -3

EDGE CASE 3: ALL NEGATIVE NODES
Input:
root = [-10, -5, -3]
Expected:
-3
Reason:
The largest value is -3.
Including other negative nodes would decrease the sum.

EDGE CASE 4: MAXIMUM PATH THROUGH THE ROOT
Input:
root = [1, 2, 3]
Expected:
6
Reason:
The path is:
2 -> 1 -> 3
Sum = 6

EDGE CASE 5: MAXIMUM PATH DOES NOT INCLUDE THE ROOT
Input:
root = [-10, 9, 20, None, None, 15, 7]
Expected:
42
Reason:
The path is:
15 -> 20 -> 7
Sum = 42

EDGE CASE 6: LEFT-SIDED TREE
Input:
root = [1, 2, None, 3]
Expected:
6
Reason:
The path is:
3 -> 2 -> 1
Sum = 6

EDGE CASE 7: RIGHT-SIDED TREE
Input:
root = [1, None, 2, None, 3]
Expected:
6
Reason:
The path is:
1 -> 2 -> 3
Sum = 6

EDGE CASE 8: TREE WITH ZERO
Input:
root = [0, -1, 1]
Expected:
1
Reason:
The best path contains only node 1.
Maximum path sum = 1

EDGE CASE 9: NEGATIVE ROOT WITH POSITIVE CHILDREN
Input:
root = [-5, 4, 8]
Expected:
8
Reason:
The path containing only node 8 gives the maximum sum.
Including -5 would decrease the sum.

EDGE CASE 10: LARGER PATH THROUGH A MIDDLE NODE
Input:
root = [5, 4, 8, 11, None, 13, 4]
Expected:
28
Reason:
The path is:
11 -> 4 -> 5 -> 8
Sum:
11 + 4 + 5 + 8 = 28

12. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Input:
root = [1, 2, 3]
Expected:
6
Test 2:
Input:
root = [-10, 9, 20, None, None, 15, 7]
Expected:
42
Test 3:
Input:
root = [-3]
Expected:
-3
Test 4:
Input:
root = [-10, -5, -3]
Expected:
-3
Test 5:
Input:
root = [5]
Expected:
5
Test 6:
Input:
root = [1, 2, None, 3]
Expected:
6
Test 7:
Input:
root = [1, None, 2, None, 3]
Expected:
6
Test 8:
Input:
root = [0, -1, 1]
Expected:
1
Test 9:
Input:
root = [-5, 4, 8]
Expected:
8
Test 10:
Input:
root = [5, 4, 8, 11, None, 13, 4]
Expected:
28

========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand the Binary Tree Maximum Path Sum problem.
[ ] I understand what a path means in a binary tree.
[ ] I understand that a path does not need to pass through the root.
[ ] I understand that a path must contain at least one node.
[ ] I understand that a node cannot appear twice in a path.
[ ] I understand what Depth-First Search (DFS) means.
[ ] I understand how recursion works.
[ ] I understand what a base case is.
[ ] I understand why we return zero for a None node.
[ ] I understand why maxSum starts at negative infinity.
[ ] I understand what self.maxSum stores.
[ ] I understand what maxGain() calculates.
[ ] I understand how the left recursive call works.
[ ] I understand how the right recursive call works.
[ ] I understand what leftGain represents.
[ ] I understand what rightGain represents.
[ ] I understand why we use max(gain, 0).
[ ] I understand why negative gains are ignored.
[ ] I understand how priceNewPath is calculated.
[ ] I understand why the maximum path can use both children.
[ ] I understand why we update maxSum at every node.
[ ] I understand why the maximum path does not need to include the root.
[ ] I understand why the function returns only one child's gain.
[ ] I understand why a returned path cannot branch.
[ ] I understand the difference between priceNewPath and the returned gain.
[ ] I understand why we call maxGain(root).
[ ] I understand why we return self.maxSum.
[ ] I understand the complete recursive dry run.
[ ] I understand why time complexity is O(N).
[ ] I understand why space complexity is O(H).
[ ] I understand why worst-case space complexity is O(N).
[ ] I understand how negative-only trees are handled.
[ ] I can write this solution without looking.

========================================================
"""
# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------
from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def buildTree(values):
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    front = 0
    while front < len(queue) and i < len(values):
        current = queue[front]
        front += 1
        if i < len(values) and values[i] is not None:
            current.left = TreeNode(values[i])
            queue.append(current.left)
        i += 1
        if i < len(values) and values[i] is not None:
            current.right = TreeNode(values[i])
            queue.append(current.right)
        i += 1
    return root

solution = Solution()
test_cases = [
    ([1, 2, 3], 6),
    ([-10, 9, 20, None, None, 15, 7], 42),
    ([-3], -3),
    ([-10, -5, -3], -3),
    ([5], 5),
    ([1, 2, None, 3], 6),
    ([1, None, 2, None, 3], 6),
    ([0, -1, 1], 1),
    ([-5, 4, 8], 8),
    ([5, 4, 8, 11, None, 13, 4], 28)
]
passed = 0
print("BINARY TREE MAXIMUM PATH SUM - TEST RESULTS")
print("----------------------------------------------")
for values, expected in test_cases:
    root = buildTree(values)
    result = solution.maxPathSum(root)
    print("Tree:", values)
    print("Expected:", expected)
    print("Actual:", result)
    if result == expected:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("----------------------------------------------")
print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")
