
"""
========================================================
PROBLEM: COPY LIST WITH RANDOM POINTER
TOPIC: LINKED LIST + HASH MAP + RECURSION
APPROACH: RECURSIVE DEEP COPY USING HASH MAP
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given a linked list of length n.
Each node contains three things:
1. val: The value stored inside the node.
2. next: A pointer to the next node.
3. random: A pointer to any node in the linked list, or None.
Return a DEEP COPY of the original linked list.
In simple words:
Create completely new nodes with the same values and
the same next and random pointer relationships.
IMPORTANT:
Every copied node must be a brand-new object.
The copied next pointer must point to a copied node.
The copied random pointer must point to a copied node.
No copied pointer can point to an original node.
A deep copy must preserve the complete linked-list structure.
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
[[7, None], [13, 0], [11, 2]]
This represents:
Node 0:
val = 7
random = None
Node 1:
val = 13
random = Node 0
Node 2:
val = 11
random = Node 2
Output:
[[7, None], [13, 0], [11, 2]]
IMPORTANT:
The output has the same values and pointer relationships.
But every output node is a NEW object.
Example 2:
Input:
[[1, 1], [2, 0]]
Original pointers:
Node 0.random -> Node 1
Node 1.random -> Node 0
Output:
Copied pointers:
Copied Node 0.random -> Copied Node 1
Copied Node 1.random -> Copied Node 0
Explanation:
The random pointers create a cycle.
The copied list must preserve this cycle without
creating duplicate nodes or entering infinite recursion.
Example 3:
Input:
[]
Output:
[]
Explanation:
The original list is empty.
There is nothing to copy.
Return None.
3. MY APPROACH: RECURSIVE DEEP COPY USING HASH MAP
--------------------------------------------------------
I use two main concepts:
1. HASH MAP (PYTHON DICTIONARY)
2. RECURSION
A. HASH MAP
The dictionary stores the relationship between original
nodes and their corresponding copied nodes.
Example:
visited = {
    original_A: copied_A,
    original_B: copied_B,
    original_C: copied_C
}
IMPORTANT:
The original node is the KEY.
The copied node is the VALUE.
Why?
Because we need to remember which original nodes have
already been copied.
If we encounter the same original node again, we return
its existing copied node instead of creating another one.
B. RECURSION
Recursion means a function calls itself.
We use recursion to copy:
1. The original node's next pointer.
2. The original node's random pointer.
Example:
copy(node.next)
Calls the same function to copy the next node.
copy(node.random)
Calls the same function to copy the random node.
MY STEPS:
1. Create an empty dictionary called visited.
2. Define a recursive helper function called copy.
3. Check whether the current node is None.
4. If it is None, return None.
5. Check whether the current node already exists in visited.
6. If it exists, return its existing copied node.
7. Create a brand-new node with the original node's value.
8. Save the original-to-copy relationship in visited.
9. Recursively copy the original node's next pointer.
10. Recursively copy the original node's random pointer.
11. Return the new copied node.
12. Start the process by calling copy(head).
WHY DO WE USE A HASH MAP?
Imagine:
A.random -> B
B.random -> A
When copying A, we copy B.
When copying B, we discover that its random pointer
leads back to A.
A has already been copied.
The dictionary allows us to return the existing copy of A.
Without the dictionary, we could repeatedly create nodes
and enter infinite recursion.
IMPORTANT:
We save the copied node in the dictionary BEFORE
recursively copying its next and random pointers.
This prevents duplicate copies and infinite recursion.
4. PYTHON SOLUTION
--------------------------------------------------------
"""
class Node:
    def __init__(self, val=0, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: Node | None) -> Node | None:
        # Store relationships between original and copied nodes
        visited = {}

        # Recursively copy each node
        def copy(node):
            # Handle an empty node
            if node is None:
                return None

            # Return the copy if this node was already visited
            if node in visited:
                return visited[node]

            # Create a brand-new node with the same value
            newNode = Node(node.val)

            # Remember the original node and its copied node
            visited[node] = newNode

            # Copy the next pointer
            newNode.next = copy(node.next)

            # Copy the random pointer
            newNode.random = copy(node.random)

            # Return the completed copied node
            return newNode

        # Start copying from the original head
        return copy(head)


"""
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
A. CREATE THE NODE CLASS
--------------------------------------------------------
class Node:
Creates a class called Node.
Every linked-list node is an object created from this class.
def __init__(self, val=0, next=None, random=None):
This is the constructor.
Python runs it whenever we create a new Node object.
It accepts three values:
val:
The value stored inside the node.
next:
The pointer to the next node.
random:
The pointer to any node in the list, or None.
self.val = val
Stores the node's value.
self.next = next
Stores the next pointer.
self.random = random
Stores the random pointer.
Example:
node = Node(7)
Creates:
val = 7
next = None
random = None
B. CREATE THE SOLUTION CLASS
--------------------------------------------------------
class Solution:
Creates a class called Solution.
LeetCode commonly uses this structure.
def copyRandomList(self, head: Node | None) -> Node | None:
Creates the function that copies the linked list.
self:
Refers to the current Solution object.
head:
The first node of the original linked list.
Node | None:
Means head can be a Node object or None.
The | symbol means either type is allowed.
-> Node | None:
Means the function returns a Node object or None.
C. CREATE THE HASH MAP
--------------------------------------------------------
visited = {}
Creates an empty Python dictionary.
A dictionary stores key-value pairs.
In this problem:
KEY = Original node.
VALUE = Copied node.
Example:
visited = {
    original_A: copied_A,
    original_B: copied_B
}
Why do we need it?
A random pointer can point to a node we have already
copied, or it can create a cycle.
The dictionary remembers existing copies.
This prevents duplicate nodes and infinite recursion.
D. DEFINE THE RECURSIVE FUNCTION
--------------------------------------------------------
def copy(node):
Creates a helper function called copy.
It receives one original node.
It returns the corresponding copied node.
IMPORTANT:
The function calls itself.
This is called recursion.
Example:
copy(node.next)
Copies the next node.
copy(node.random)
Copies the random node.
Both operations use the same helper function.
E. HANDLE AN EMPTY NODE
--------------------------------------------------------
if node is None:
    return None
Checks whether the current node is None.
If it is None, there is no node to copy.
Therefore, return None.
Example:
node.next = None
Then:
copy(node.next)
Becomes:
copy(None)
The function returns None.
This preserves the end of the linked list.
It also handles an empty original list.
F. CHECK WHETHER THE NODE WAS ALREADY COPIED
--------------------------------------------------------
if node in visited:
    return visited[node]
THIS IS ONE OF THE MOST IMPORTANT PARTS.
PART 1:
node in visited
Checks whether the original node already exists as
a key inside the dictionary.
PART 2:
return visited[node]
Returns the copied node associated with that original node.
Example:
visited = {
    original_A: copied_A
}
If we call:
copy(original_A)
The condition is True.
The function returns copied_A.
It does not create another node.
WHY IS THIS IMPORTANT?
Imagine:
A.random -> B
B.random -> A
While copying B, we reach A again.
A already has a copied node.
We return that existing copy.
This prevents infinite recursion.
G. CREATE A BRAND-NEW NODE
--------------------------------------------------------
newNode = Node(node.val)
Creates a completely new Node object.
node.val:
Gets the value from the original node.
Node(node.val):
Creates a new node with that same value.
Example:
Original:
A.val = 7
Copied:
A_copy.val = 7
IMPORTANT:
The values are equal.
But the objects are different.
Original A is not Copied A.
This is what makes it a deep copy.
H. SAVE THE ORIGINAL-TO-COPY RELATIONSHIP
--------------------------------------------------------
visited[node] = newNode
Stores the relationship in the dictionary.
The original node becomes the key.
The copied node becomes the value.
Example:
visited[original_A] = copied_A
WHY DO WE DO THIS BEFORE RECURSION?
Because the next or random pointer might lead back
to the current original node.
If we save the copy first, the recursive function
can find it in the dictionary.
It will return the existing copy instead of creating
another one.
IMPORTANT:
CREATE THE COPY.
SAVE IT IN THE DICTIONARY.
THEN FOLLOW ITS POINTERS.
I. COPY THE NEXT POINTER
--------------------------------------------------------
newNode.next = copy(node.next)
This line copies the original node's next connection.
Break it into three parts:
PART 1:
node.next
Gets the next original node.
PART 2:
copy(node.next)
Recursively obtains the copied version of that node.
PART 3:
newNode.next = ...
Connects the new node to the copied next node.
Example:
Original:
A.next -> B
Copied:
A_copy.next -> B_copy
The copied pointer must never point to original B.
J. COPY THE RANDOM POINTER
--------------------------------------------------------
newNode.random = copy(node.random)
This line copies the original node's random connection.
It uses the same process as the next pointer.
Example:
Original:
A.random -> C
Copied:
A_copy.random -> C_copy
There are three possible situations:
1. The random pointer is None.
   copy(None) returns None.
2. The random node has already been copied.
   The dictionary returns its existing copy.
3. The random node has not been copied.
   The function creates and stores its copy.
K. RETURN THE COPIED NODE
--------------------------------------------------------
return newNode
Returns the copied node after its next and random
pointers have been processed.
This finishes the current recursive call.
L. START THE COPYING PROCESS
--------------------------------------------------------
return copy(head)
Starts the recursive process from the original head.
The helper function follows the next and random pointers.
It returns the copied head.
That is the head of the new linked list.
6. COMPLETE DRY RUN
--------------------------------------------------------
Original linked list:
A:
val = 7
next = B
random = C
B:
val = 13
next = C
random = A
C:
val = 11
next = None
random = C
INITIAL STATE:
visited = {}
STEP 1: START COPYING A
--------------------------------------------------------
Call:
copy(A)
A is not None.
A is not in visited.
Create:
A_copy = Node(7)
Save:
visited = {
    A: A_copy
}
Now copy A.next:
A_copy.next = copy(B)
STEP 2: COPY B
--------------------------------------------------------
Call:
copy(B)
B is not None.
B is not in visited.
Create:
B_copy = Node(13)
Save:
visited = {
    A: A_copy,
    B: B_copy
}
Now copy B.next:
B_copy.next = copy(C)
STEP 3: COPY C
--------------------------------------------------------
Call:
copy(C)
C is not None.
C is not in visited.
Create:
C_copy = Node(11)
Save:
visited = {
    A: A_copy,
    B: B_copy,
    C: C_copy
}
Now copy C.next:
C_copy.next = copy(None)
The function returns None.
Therefore:
C_copy.next = None
Now copy C.random:
C_copy.random = copy(C)
But C already exists in visited.
Therefore:
return visited[C]
Result:
C_copy.random = C_copy
C points randomly to itself.
Return C_copy.
STEP 4: FINISH COPYING B
--------------------------------------------------------
We return to the recursive call for B.
Its next pointer is now:
B_copy.next = C_copy
Now copy B.random:
B_copy.random = copy(A)
A already exists in visited.
Therefore:
return visited[A]
Result:
B_copy.random = A_copy
Return B_copy.
STEP 5: FINISH COPYING A
--------------------------------------------------------
We return to the recursive call for A.
Its next pointer is now:
A_copy.next = B_copy
Now copy A.random:
A_copy.random = copy(C)
C already exists in visited.
Therefore:
return visited[C]
Result:
A_copy.random = C_copy
Return A_copy.
FINAL DICTIONARY:
A -> A_copy
B -> B_copy
C -> C_copy
FINAL COPIED LIST:
A_copy -> B_copy -> C_copy
Random pointers:
A_copy.random -> C_copy
B_copy.random -> A_copy
C_copy.random -> C_copy
FINAL RESULT:
The copied list has the same values and pointer relationships.
Every copied node is a new object.
No copied pointer points to an original node.
7. WHY THE HASH MAP PREVENTS INFINITE RECURSION
--------------------------------------------------------
Consider:
A.random -> B
B.random -> A
There is a cycle.
Without the dictionary, the recursive process could be:
Copy A
  Copy B
    Copy A
      Copy B
        Copy A
          ...
This could continue indefinitely.
The dictionary stops this.
When A is copied:
visited[A] = A_copy
When B points back to A:
if A in visited:
    return visited[A]
The function returns A_copy.
It does not create another A_copy.
IMPORTANT:
We must save the copied node BEFORE recursively
following next and random pointers.
This is the key idea behind copying structures
that contain cycles.
8. TIME COMPLEXITY
--------------------------------------------------------
O(N)
Where:
N = Number of original linked-list nodes.
There are three important operations.
1. NODE CREATION
newNode = Node(node.val)
Every original node is copied only once.
Total node creations = N.
2. DICTIONARY OPERATIONS
visited[node] = newNode
if node in visited:
    return visited[node]
Every original node is inserted once.
Later visits use dictionary lookup.
Dictionary lookup and insertion take O(1) average time.
3. POINTER PROCESSING
newNode.next = copy(node.next)
newNode.random = copy(node.random)
Each node has one next pointer and one random pointer.
Both are processed once for each newly copied node.
IMPORTANT:
The recursive function may be called more than N times.
However, when a node is already in visited, it returns
immediately without copying that node again.
Therefore, every original node is fully processed once.
TOTAL TIME COMPLEXITY:
O(N)
9. SPACE COMPLEXITY
--------------------------------------------------------
O(N)
There are two important sources of additional memory.
1. HASH MAP
visited = {}
In the worst case, the dictionary stores one entry
for every original node.
Dictionary space = O(N).
2. RECURSION CALL STACK
def copy(node):
The function calls itself recursively.
In the worst case, the recursive calls can reach
a depth of N.
Recursion stack space = O(N).
TOTAL AUXILIARY SPACE:
Dictionary = O(N)
Recursion stack = O(N)
Therefore:
SPACE COMPLEXITY = O(N)
IMPORTANT:
The N copied nodes also require O(N) memory.
They are the required output.
The auxiliary space above describes the dictionary
and recursion stack, excluding the copied output.
10. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: EMPTY LIST
Input:
head = None
Expected:
None
Reason:
There are no nodes to copy.
EDGE CASE 2: ONE NODE WITH NO RANDOM POINTER
Input:
[(7, None)]
Expected:
One new node with value 7.
Reason:
The copied node has:
next = None
random = None
EDGE CASE 3: ONE NODE POINTS TO ITSELF
Input:
[(7, 0)]
Expected:
One copied node whose random points to itself.
Reason:
The dictionary returns the existing copied node.
EDGE CASE 4: TWO NODES POINT TO EACH OTHER
Input:
[(1, 1), (2, 0)]
Expected:
Copied Node 0.random -> Copied Node 1.
Copied Node 1.random -> Copied Node 0.
Reason:
The dictionary preserves the cycle.
EDGE CASE 5: ALL RANDOM POINTERS ARE NONE
Input:
[(1, None), (2, None), (3, None)]
Expected:
Three new nodes with all random pointers set to None.
EDGE CASE 6: MULTIPLE NODES SHARE ONE RANDOM TARGET
Input:
[(1, 2), (2, 2), (3, None)]
Expected:
Copied Nodes 0 and 1 both point randomly to Copied Node 2.
EDGE CASE 7: RANDOM POINTER POINTS BACKWARD
Input:
[(1, None), (2, 0)]
Expected:
Copied Node 1.random -> Copied Node 0.
EDGE CASE 8: RANDOM POINTER POINTS FORWARD
Input:
[(1, 2), (2, None), (3, None)]
Expected:
Copied Node 0.random -> Copied Node 2.
EDGE CASE 9: RANDOM POINTER POINTS TO ITSELF
Input:
[(1, None), (2, 1)]
Expected:
Copied Node 1.random -> Copied Node 1.
EDGE CASE 10: MULTIPLE RANDOM CONNECTIONS AND A CYCLE
Input:
[(7, 3), (13, 3), (11, 1), (10, 0)]
Expected:
All random pointers point to their corresponding copied nodes.
11. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Input:
[]
Expected:
Empty copied list.
Test 2:
Input:
[(7, None)]
Expected:
One copied node with no random pointer.
Test 3:
Input:
[(7, 0)]
Expected:
One copied node points randomly to itself.
Test 4:
Input:
[(7, 1), (13, 0)]
Expected:
Two copied nodes point randomly to each other.
Test 5:
Input:
[(7, 2), (13, 0), (11, 2)]
Expected:
Random pointers are preserved.
Test 6:
Input:
[(1, None), (2, None), (3, None)]
Expected:
All random pointers are None.
Test 7:
Input:
[(1, 2), (2, 2), (3, None)]
Expected:
Two nodes share the same random target.
Test 8:
Input:
[(1, None), (2, 0)]
Expected:
Second node points randomly to the first.
Test 9:
Input:
[(1, 2), (2, None), (3, None)]
Expected:
First node points randomly to the third.
Test 10:
Input:
[(7, 3), (13, 3), (11, 1), (10, 0)]
Expected:
All values and random connections are copied correctly.
========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand the Copy List with Random Pointer problem.
[ ] I understand what a linked-list node contains.
[ ] I understand the difference between next and random.
[ ] I understand what a deep copy means.
[ ] I understand why copied nodes must be new objects.
[ ] I understand why copied pointers cannot point to original nodes.
[ ] I understand what a Python dictionary is.
[ ] I understand original nodes as dictionary keys.
[ ] I understand copied nodes as dictionary values.
[ ] I understand why we need the visited dictionary.
[ ] I understand what recursion means.
[ ] I understand why we create a helper function.
[ ] I understand why None is the base case.
[ ] I understand how if node in visited works.
[ ] I understand why we return visited[node].
[ ] I understand how Node(node.val) creates a new object.
[ ] I understand why we save the copy before recursion.
[ ] I understand how copy(node.next) works.
[ ] I understand how copy(node.random) works.
[ ] I understand how the dictionary prevents infinite recursion.
[ ] I understand how the algorithm handles cycles.
[ ] I understand why each node is copied only once.
[ ] I understand how the copied head is returned.
[ ] I understand why time complexity is O(N).
[ ] I understand why dictionary space is O(N).
[ ] I understand why recursion stack space is O(N).
[ ] I understand the difference between auxiliary space and output space.
[ ] I can write this solution without looking.
========================================================
"""
# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------
def create_linked_list(data):
    if not data:
        return None

    # Create all original nodes first
    nodes = [Node(value) for value, random_index in data]

    # Connect the next pointers
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]

    # Connect the random pointers
    for i, (value, random_index) in enumerate(data):
        if random_index is not None:
            nodes[i].random = nodes[random_index]

    return nodes[0]


def verify_copy(original, copied, data):
    # Collect original nodes
    original_nodes = []
    current = original
    while current is not None:
        original_nodes.append(current)
        current = current.next

    # Collect copied nodes
    copied_nodes = []
    current = copied
    while current is not None:
        copied_nodes.append(current)
        current = current.next

    # Check the number of nodes
    if len(original_nodes) != len(data):
        return False
    if len(copied_nodes) != len(data):
        return False

    # Ensure original and copied nodes are different objects
    if any(a is b for a, b in zip(original_nodes, copied_nodes)):
        return False

    # Ensure every copied node is a distinct object
    if len({id(node) for node in copied_nodes}) != len(copied_nodes):
        return False

    # Check values and random pointer relationships
    for i, (value, random_index) in enumerate(data):
        copied_node = copied_nodes[i]

        if copied_node.val != value:
            return False

        # Check next pointer
        expected_next = copied_nodes[i + 1] if i + 1 < len(data) else None
        if copied_node.next is not expected_next:
            return False

        # Check random pointer
        expected_random = (
            copied_nodes[random_index]
            if random_index is not None else None
        )
        if copied_node.random is not expected_random:
            return False

    return True


solution = Solution()

test_cases = [
    [],
    [(7, None)],
    [(7, 0)],
    [(7, 1), (13, 0)],
    [(7, 2), (13, 0), (11, 2)],
    [(1, None), (2, None), (3, None)],
    [(1, 2), (2, 2), (3, None)],
    [(1, None), (2, 0)],
    [(1, 2), (2, None), (3, None)],
    [(7, 3), (13, 3), (11, 1), (10, 0)]
]

passed = 0

print("COPY LIST WITH RANDOM POINTER - TEST RESULTS")
print("---------------------------------------------")

for data in test_cases:
    original = create_linked_list(data)
    copied = solution.copyRandomList(original)
    result = verify_copy(original, copied, data)

    print("Input:", data)
    print("Expected: Correct deep copy")
    print("Actual:", "Correct deep copy" if result else "Incorrect copy")

    if result:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")

    print("---------------------------------------------")

print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")
