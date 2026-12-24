
"""
========================================================
PROBLEM: KTH SMALLEST ELEMENT IN A BST
TOPIC: BINARY TREE / BINARY SEARCH TREE
APPROACH: ITERATIVE INORDER TRAVERSAL USING STACK
========================================================

1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given the root of a Binary Search Tree (BST) and an integer k:
Return the kth smallest value in the tree.
IMPORTANT:
k is 1-indexed.
This means:
k = 1 means the smallest value.
k = 2 means the second smallest value.
k = 3 means the third smallest value.
And so on.
A BINARY SEARCH TREE HAS THREE IMPORTANT PROPERTIES:
1. Values in the left subtree are smaller than the root.
2. Values in the right subtree are greater than the root.
3. Both left and right subtrees are also Binary Search Trees.
IMPORTANT BST PROPERTY:
Inorder traversal of a BST visits values in ascending order.
INORDER TRAVERSAL:
LEFT → ROOT → RIGHT
Example:
BST values = [3, 1, 4, 2]
Inorder traversal = [1, 2, 3, 4]
If k = 1:
Answer = 1
If k = 2:
Answer = 2
If k = 3:
Answer = 3
If k = 4:
Answer = 4

2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
root = [3, 1, 4, None, 2]
k = 1
Output:
1
Explanation:
The BST looks like this:
        3
       / \
      1   4
       \
        2
Inorder traversal:
[1, 2, 3, 4]
We need the 1st smallest value.
Therefore:
Answer = 1
Example 2:
Input:
root = [3, 1, 4, None, 2]
k = 2
Output:
2
Explanation:
Inorder traversal:
[1, 2, 3, 4]
The second smallest value is 2.
Example 3:
Input:
root = [5, 3, 6, 2, 4, None, None, 1]
k = 3
Output:
3
Explanation:
Inorder traversal:
[1, 2, 3, 4, 5, 6]
The third smallest value is 3.

3. MY APPROACH: ITERATIVE INORDER TRAVERSAL
--------------------------------------------------------
I use two main things:
1. STACK
2. COUNTER (k)
IMPORTANT:
Unlike the recursive approach, I do not store all node values in another list.
I use a stack to control the traversal.
I visit nodes in ascending order.
Every time I visit a node, I decrease k by 1.
When k becomes zero, I have found the kth smallest value.
MY STEPS:
1. Create an empty stack.
2. Set current = root.
3. Continue while current is not None or the stack is not empty.
4. Move as far left as possible:
   a. Push the current node onto the stack.
   b. Move current to its left child.
5. When current becomes None:
   a. Pop the top node from the stack.
   b. This is the next node in inorder traversal.
6. Decrease k by 1 because we have visited one node.
7. Check whether k is zero.
8. If k is zero:
   a. Return the current node's value.
9. Otherwise, move current to the right child.
10. Continue until the kth smallest node is found.
IMPORTANT:
We do not need to visit every node.
As soon as we find the kth node, we stop.
WHY DOES THIS WORK?
Inorder traversal visits BST values in ascending order.
The first visited node is the smallest.
The second visited node is the second smallest.
The third visited node is the third smallest.
Therefore:
The kth visited node is the kth smallest node.

4. PYTHON SOLUTION
--------------------------------------------------------
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def kthSmallest(self, root: TreeNode, k: int) -> int:
        # Create a stack to store nodes during inorder traversal
        stack = []
        # Start traversal from the root node
        current = root
        # Continue while there are nodes to process
        while current is not None or stack:
            # Move as far left as possible
            while current is not None:
                # Push the current node onto the stack
                stack.append(current)
                # Move to the left child
                current = current.left
            # Visit the top node by removing it from the stack
            current = stack.pop()
            # Decrease k because we have visited one node
            k -= 1
            # Check whether we have reached the kth smallest node
            if k == 0:
                # Return the value of the kth smallest node
                return current.val
            # Move to the right subtree
            current = current.right
        # Return -1 if k is invalid
        return -1


"""
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
class TreeNode:
Creates a class called TreeNode.
It represents one node in a binary tree.
def __init__(self, val=0, left=None, right=None):
This is the constructor.
It runs when we create a new TreeNode.
self:
Refers to the current node.
val:
Stores the node's value.
left:
Stores the reference to the left child.
right:
Stores the reference to the right child.
self.val = val
Stores the node's value inside the node.
self.left = left
Stores the left child.
self.right = right
Stores the right child.
Example:
root = TreeNode(3)
This creates a node with value 3.
root.val = 3
root.left = None
root.right = None
IMPORTANT:
Each node can connect to two other nodes:
A left child and a right child.

A. CREATE THE SOLUTION CLASS AND FUNCTION
--------------------------------------------------------
class Solution:
Creates a class called Solution.
LeetCode commonly uses this class structure.
def kthSmallest(self, root: TreeNode, k: int) -> int:
Creates a function called kthSmallest.
self:
Refers to the current object of the class.
root:
The root node of the BST.
k:
The position of the smallest value we want to find.
int:
Means that the function returns an integer.
-> int:
Means the function is expected to return one integer.

B. CREATE THE STACK
--------------------------------------------------------
stack = []
Creates an empty Python list.
We use this list as a stack.
A stack follows LIFO:
LAST IN, FIRST OUT.
IMPORTANT STACK OPERATIONS:
append():
Pushes an element onto the stack.
pop():
Removes and returns the last element.
Example:
stack = []
stack.append(3)
stack.append(1)
stack.append(2)
Now:
stack = [3, 1, 2]
The top element is:
stack[-1] = 2
If we execute:
stack.pop()
It returns 2.
Now:
stack = [3, 1]
WHY DO WE NEED A STACK?
We need to remember the nodes we visit while moving left.
When we cannot move further left, we return to the most recently stored node.
The stack helps us do this without recursion.

C. START FROM THE ROOT
--------------------------------------------------------
current = root
Creates a variable called current.
It initially points to the root node.
Example:
        3
       / \
      1   4
       \
        2
current = root
current.val = 3
IMPORTANT:
current stores a reference to a TreeNode.
It does not store only the node's integer value.
This allows us to access:
current.val
current.left
current.right

D. THE MAIN WHILE LOOP
--------------------------------------------------------
while current is not None or stack:
This is the main loop of the algorithm.
It has two conditions.
CONDITION 1:
current is not None
Checks whether current points to a real node.
If true:
We still have a node to process.
CONDITION 2:
stack
Checks whether the stack is not empty.
An empty list is False in Python.
A non-empty list is True.
WHY DO WE CHECK BOTH CONDITIONS?
Because we need to process nodes in two situations.
SITUATION 1:
current is not None.
We still need to move through the tree.
SITUATION 2:
The stack contains nodes waiting to be visited.
Even if current is None, we may still have nodes inside the stack.
IMPORTANT:
The algorithm finishes only when:
current is None
AND
stack is empty.
We use OR because either condition can mean there is still work to do.

E. MOVE AS FAR LEFT AS POSSIBLE
--------------------------------------------------------
while current is not None:
This is the inner while loop.
It moves through the left side of the tree.
Why?
Because inorder traversal follows:
LEFT → ROOT → RIGHT
We must visit the left subtree before the current node.
Example:
        3
       /
      1
       \
        2
Starting from 3:
We first move to 1.
We cannot move further left from 1.
Therefore, we are ready to visit 1.
IMPORTANT:
We do not immediately visit a node when we reach it.
First, we push it onto the stack.
We only visit it when we pop it.

F. PUSH THE CURRENT NODE
--------------------------------------------------------
stack.append(current)
Adds the current node onto the top of the stack.
Example:
current = node 3
stack.append(current)
stack = [3]
Then we move to the left child.
Suppose:
current = node 1
stack.append(current)
stack = [3, 1]
Now node 1 is at the top.
WHY DO WE PUSH NODES?
Because we need to remember the parent nodes.
After finishing the left subtree, we return to the parent.
The stack remembers which node we must visit next.
IMPORTANT:
We store NODE REFERENCES.
We do not store only node values.
Why?
Because after visiting a node, we still need access to its right child.

G. MOVE TO THE LEFT CHILD
--------------------------------------------------------
current = current.left
Moves current to its left child.
Example:
        3
       /
      1
Starting:
current = node 3
After:
current = current.left
current = node 1
Now we can continue moving left.
If the current node has no left child:
current.left = None
Then:
current = None
The inner while loop stops.
IMPORTANT:
When current becomes None, it does not mean the entire algorithm is finished.
We may still have nodes waiting inside the stack.

H. POP THE NEXT NODE
--------------------------------------------------------
current = stack.pop()
Removes and returns the top node from the stack.
This is the moment when we VISIT the node.
Example:
stack = [3, 1]
stack.pop() returns node 1.
After popping:
stack = [3]
Therefore:
current = node 1
We have now visited node 1.
WHY IS THIS THE CORRECT NODE?
Because we moved as far left as possible.
Inorder traversal always visits the left subtree first.
Therefore, node 1 is the next smallest value.

I. DECREASE K
--------------------------------------------------------
k -= 1
This is shorthand for:
k = k - 1
It decreases k by one.
Why?
Because we have visited one node.
Every visited node represents one position in ascending order.
Example:
Initially:
k = 3
After visiting the first node:
k = 2
After visiting the second node:
k = 1
After visiting the third node:
k = 0
IMPORTANT:
We decrease k AFTER popping the node.
Why?
Because popping the node means we have reached and visited that node.

J. CHECK WHETHER K IS ZERO
--------------------------------------------------------
if k == 0:
Checks whether we have visited the kth node.
Example:
Initially:
k = 2
First visited node:
k = 1
Second visited node:
k = 0
Now the condition is:
if 0 == 0
TRUE.
We have found the second smallest value.
WHY DO WE RETURN IMMEDIATELY?
Because inorder traversal visits nodes in ascending order.
Once we reach the kth node, we already know the answer.
There is no reason to visit the remaining nodes.
This is called EARLY TERMINATION.

K. RETURN THE NODE VALUE
--------------------------------------------------------
return current.val
Returns the value stored inside the current node.
Example:
current.val = 2
The function returns:
2
IMPORTANT:
We return current.val.
We do not return current.
Why?
The question asks for the node's integer value, not the entire node.

L. MOVE TO THE RIGHT CHILD
--------------------------------------------------------
current = current.right
If we have not found the answer:
We move to the right subtree.
Why?
Because inorder traversal follows:
LEFT → ROOT → RIGHT
We have already visited:
1. The left subtree.
2. The current node.
Now we must visit the right subtree.
Example:
        3
       / \
      1   4
       \
        2
After visiting node 1:
current = node 1
current.right = node 2
Therefore:
current = node 2
Now the algorithm processes node 2.
IMPORTANT:
After moving right, the main loop continues.
The inner while loop will move as far left as possible again.

M. RETURN -1
--------------------------------------------------------
return -1
This line is reached only if the traversal finishes without finding the kth node.
It handles an invalid k, such as:
k = 0
or
k greater than the number of nodes.
IMPORTANT:
LeetCode guarantees a valid k for this problem.
Therefore, this return is mainly a safety fallback.

6. COMPLETE DRY RUN
--------------------------------------------------------
Input:
root = [3, 1, 4, None, 2]
k = 1
BST:
        3
       / \
      1   4
       \
        2
INITIAL STATE:
stack = []
current = node 3
k = 1
ITERATION 1: MOVE LEFT FROM NODE 3
current = node 3
current is not None.
Push node 3.
stack = [3]
Move left:
current = node 1
ITERATION 2: MOVE LEFT FROM NODE 1
current = node 1
current is not None.
Push node 1.
stack = [3, 1]
Move left:
current = None
Node 1 has no left child.
The inner while loop stops.
ITERATION 3: VISIT THE NEXT NODE
The stack is:
[3, 1]
Pop the top node:
current = node 1
stack = [3]
We have visited node 1.
Decrease k:
k = k - 1
k = 1 - 1
k = 0
CHECK:
k == 0
TRUE.
We return:
current.val = 1
FINAL RESULT:
1
IMPORTANT:
We stop immediately.
We do not visit nodes 2, 3, or 4.
That is why this solution is efficient when k is small.

7. COMPLETE DRY RUN WITH K = 3
--------------------------------------------------------
Input:
root = [3, 1, 4, None, 2]
k = 3
BST:
        3
       / \
      1   4
       \
        2
INITIAL STATE:
stack = []
current = node 3
k = 3
ITERATION 1:
current = node 3
Push node 3.
stack = [3]
Move left.
current = node 1
ITERATION 2:
current = node 1
Push node 1.
stack = [3, 1]
Move left.
current = None
We cannot move further left.
ITERATION 3: VISIT NODE 1
Pop node 1.
stack = [3]
current = node 1
Decrease k:
k = 3 - 1
k = 2
Check:
k == 0
FALSE.
Move right:
current = node 2
ITERATION 4: VISIT NODE 2
Node 2 has no left child.
Therefore, we do not push anything.
Pop the top node:
current = node 2
stack = [3]
Decrease k:
k = 2 - 1
k = 1
Check:
k == 0
FALSE.
Move right:
current = None
ITERATION 5: VISIT NODE 3
current is None.
But the stack is not empty.
Therefore, the main while loop continues.
Pop node 3.
stack = []
current = node 3
Decrease k:
k = 1 - 1
k = 0
Check:
k == 0
TRUE.
Return:
current.val = 3
FINAL RESULT:
3
INORDER VISIT ORDER:
1 → 2 → 3
The third smallest value is 3.

8. WHY THIS IS INORDER TRAVERSAL
--------------------------------------------------------
Inorder traversal follows:
LEFT → ROOT → RIGHT
Let's understand each step.
1. LEFT:
Visit every node in the left subtree first.
2. ROOT:
Visit the current node.
3. RIGHT:
Visit every node in the right subtree.
Example:
        5
       / \
      3   7
     / \
    2   4
Inorder traversal:
2 → 3 → 4 → 5 → 7
Why is this important?
Because this is a Binary Search Tree.
Every value in the left subtree is smaller.
Every value in the right subtree is greater.
Therefore:
Inorder traversal produces values in ascending order.
IMPORTANT:
This property is specific to a valid BST.
Inorder traversal of an ordinary binary tree does not necessarily produce sorted values.

9. WHY DO WE USE A STACK INSTEAD OF RECURSION?
--------------------------------------------------------
There are two ways to perform inorder traversal.
1. RECURSIVE INORDER TRAVERSAL
We call the same function for:
The left child.
The current node.
The right child.
The programming language manages the function calls using the call stack.
2. ITERATIVE INORDER TRAVERSAL
We manually create a stack.
We use:
append()
pop()
We control when nodes are visited.
WHY DO I PREFER ITERATIVE HERE?
1. We can stop immediately when k becomes zero.
2. We do not need to store every node value in another list.
3. We avoid recursion depth limitations.
4. We control the traversal using an explicit stack.
IMPORTANT COMPARISON:
Recursive approach that stores all values:
Time = O(N)
Space = O(N) for the result list, plus O(H) recursion stack.
Iterative approach:
Time = O(H + K)
Space = O(H) for the stack.
Where:
N = Number of nodes.
H = Height of the tree.
K = The requested position.
The iterative approach is especially useful when k is small.
IMPORTANT:
Recursion is not always worse.
Both approaches are valid.
The iterative approach is preferable here because it supports early termination and avoids recursion depth problems.

10. TIME COMPLEXITY
--------------------------------------------------------
O(H + K)
Where:
H = Height of the BST.
K = The requested position.
Let's understand why.
1. MOVING LEFT AND PUSHING NODES
The algorithm moves down the tree and pushes nodes onto the stack.
In the worst case, it may travel from the root to the deepest leftmost node.
This takes O(H).
2. VISITING K NODES
Inorder traversal visits nodes in ascending order.
We stop after visiting K nodes.
Therefore, we perform K node visits.
This takes O(K).
TOTAL:
O(H) + O(K)
TIME COMPLEXITY = O(H + K)
IMPORTANT:
The worst-case time complexity is O(N).
Why?
In a completely unbalanced BST:
H = N
Also, K can be N.
Therefore:
O(H + K) = O(N)
BALANCED BST:
For a balanced BST:
H = O(log N)
If K is small:
Time = O(log N + K)
IMPORTANT:
The solution does not always visit every node.
It stops as soon as the kth node is found.

11. SPACE COMPLEXITY
--------------------------------------------------------
O(H)
Where:
H = Height of the BST.
The stack stores nodes while we move down the tree.
Let's understand the two situations.
SITUATION 1: BALANCED BST
Example:
        4
       / \
      2   6
     / \ / \
    1  3 5  7
The tree height is approximately:
H = log N
The stack stores nodes along a path.
Therefore:
Space = O(log N)
SITUATION 2: COMPLETELY UNBALANCED BST
Example:
1
 \
  2
   \
    3
     \
      4
The tree height is:
H = N
Depending on the traversal direction, the stack can store up to N nodes.
Therefore:
Space = O(N)
IMPORTANT:
We do not create another list containing all node values.
The stack is our main additional data structure.
TOTAL SPACE COMPLEXITY:
SPACE = O(H)

12. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: SMALLEST VALUE
Input:
root = [3, 1, 4, None, 2]
k = 1
Expected:
1
Reason:
The first node visited by inorder traversal is the smallest.
EDGE CASE 2: LARGEST VALUE
Input:
root = [3, 1, 4, None, 2]
k = 4
Expected:
4
Reason:
The fourth node visited is the largest.
EDGE CASE 3: ONLY ONE NODE
Input:
root = [5]
k = 1
Expected:
5
Reason:
The tree contains only one value.
EDGE CASE 4: LEFT-SKEWED BST
Input:
root = [4, 3, None, 2, None, 1]
k = 2
Expected:
2
Reason:
Inorder traversal:
[1, 2, 3, 4]
The second smallest value is 2.
EDGE CASE 5: RIGHT-SKEWED BST
Input:
root = [1, None, 2, None, 3, None, 4]
k = 3
Expected:
3
Reason:
Inorder traversal:
[1, 2, 3, 4]
The third smallest value is 3.
EDGE CASE 6: SECOND SMALLEST VALUE
Input:
root = [3, 1, 4, None, 2]
k = 2
Expected:
2
Reason:
Inorder traversal:
[1, 2, 3, 4]
EDGE CASE 7: ALL NODES
Input:
root = [3, 1, 4, None, 2]
k = 4
Expected:
4
Reason:
We must visit every node to find the fourth smallest value.
EDGE CASE 8: INVALID K = 0
Input:
root = [3, 1, 4, None, 2]
k = 0
Expected:
-1
Reason:
K is 1-indexed.
There is no zeroth smallest value.
EDGE CASE 9: K GREATER THAN THE NUMBER OF NODES
Input:
root = [5, 3, 6]
k = 4
Expected:
-1
Reason:
The tree contains only three nodes.
There is no fourth smallest value.
EDGE CASE 10: EMPTY TREE
Input:
root = None
k = 1
Expected:
-1
Reason:
There are no nodes to visit.

13. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Input:
root = [3, 1, 4, None, 2]
k = 1
Expected:
1
Test 2:
Input:
root = [3, 1, 4, None, 2]
k = 2
Expected:
2
Test 3:
Input:
root = [3, 1, 4, None, 2]
k = 3
Expected:
3
Test 4:
Input:
root = [3, 1, 4, None, 2]
k = 4
Expected:
4
Test 5:
Input:
root = [5]
k = 1
Expected:
5
Test 6:
Input:
root = [4, 3, None, 2, None, 1]
k = 2
Expected:
2
Test 7:
Input:
root = [1, None, 2, None, 3, None, 4]
k = 3
Expected:
3
Test 8:
Input:
root = [5, 3, 6, 2, 4, None, None, 1]
k = 3
Expected:
3
Test 9:
Input:
root = None
k = 1
Expected:
-1
Test 10:
Input:
root = [5, 3, 6]
k = 4
Expected:
-1

========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand the Kth Smallest Element problem.
[ ] I understand what a Binary Search Tree is.
[ ] I understand the BST left and right properties.
[ ] I understand what inorder traversal means.
[ ] I understand LEFT → ROOT → RIGHT.
[ ] I understand why inorder traversal sorts BST values.
[ ] I understand what a TreeNode represents.
[ ] I understand the TreeNode constructor.
[ ] I understand self.val, self.left, and self.right.
[ ] I understand what root represents.
[ ] I understand why we create an empty stack.
[ ] I understand LIFO: Last In, First Out.
[ ] I understand stack.append().
[ ] I understand stack.pop().
[ ] I understand why we store node references.
[ ] I understand what current represents.
[ ] I understand the main while loop.
[ ] I understand why we use OR in the main loop.
[ ] I understand why we move as far left as possible.
[ ] I understand why we push nodes before visiting them.
[ ] I understand why current becomes None.
[ ] I understand why current being None does not mean the algorithm is finished.
[ ] I understand why popping a node means visiting it.
[ ] I understand why we decrease k after visiting a node.
[ ] I understand what k -= 1 means.
[ ] I understand why we check k == 0.
[ ] I understand early termination.
[ ] I understand why we return current.val.
[ ] I understand why we move to the right child.
[ ] I understand how the stack replaces recursive function calls.
[ ] I understand the complete dry run for k = 1.
[ ] I understand the complete dry run for k = 3.
[ ] I understand why we do not need to visit every node.
[ ] I understand why time complexity is O(H + K).
[ ] I understand why worst-case time complexity is O(N).
[ ] I understand why space complexity is O(H).
[ ] I understand the difference between balanced and unbalanced BSTs.
[ ] I understand why the iterative approach avoids recursion depth problems.
[ ] I can explain recursive versus iterative traversal in an interview.
[ ] I can write this solution without looking.

========================================================
"""
# ------------------------------------------------------
# HELPER FUNCTION: BUILD A BST FROM LEVEL-ORDER VALUES
# ------------------------------------------------------
def buildTree(values):
    # Handle an empty tree
    if not values or values[0] is None:
        return None
    # Create the root node
    root = TreeNode(values[0])
    # Use a queue to store nodes waiting for children
    queue = [root]
    # Track the current position in the input list
    i = 1
    # Continue while there are nodes in the queue
    while queue and i < len(values):
        # Remove the next parent node from the queue
        current = queue.pop(0)
        # Build the left child if a value is available
        if i < len(values) and values[i] is not None:
            current.left = TreeNode(values[i])
            queue.append(current.left)
        # Move to the next input value
        i += 1
        # Build the right child if a value is available
        if i < len(values) and values[i] is not None:
            current.right = TreeNode(values[i])
            queue.append(current.right)
        # Move to the next input value
        i += 1
    # Return the completed BST
    return root


# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------
solution = Solution()
test_cases = [
    ([3, 1, 4, None, 2], 1, 1),
    ([3, 1, 4, None, 2], 2, 2),
    ([3, 1, 4, None, 2], 3, 3),
    ([3, 1, 4, None, 2], 4, 4),
    ([5], 1, 5),
    ([4, 3, None, 2, None, 1], 2, 2),
    ([1, None, 2, None, 3, None, 4], 3, 3),
    ([5, 3, 6, 2, 4, None, None, 1], 3, 3),
    (None, 1, -1),
    ([5, 3, 6], 4, -1),
    ([3, 1, 4, None, 2], 0, -1)
]
passed = 0
print("KTH SMALLEST ELEMENT IN A BST - TEST RESULTS")
print("----------------------------------------------")
for values, k, expected in test_cases:
    root = buildTree(values)
    result = solution.kthSmallest(root, k)
    print("BST:", values)
    print("K:", k)
    print("Expected:", expected)
    print("Actual:", result)
    if result == expected:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("----------------------------------------------")
print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")
