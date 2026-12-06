"""
========================================================
PROBLEM: LRU CACHE
TOPIC: HASH MAP + DOUBLY LINKED LIST
APPROACH: HASH MAP + DOUBLY LINKED LIST
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Design a data structure that follows the rules of a Least
Recently Used (LRU) Cache.
An LRU Cache stores key-value pairs.
Each key is connected to a value.
Example:
Key = 1
Value = 100
This means:
1 -> 100
The cache has a fixed capacity.
Capacity means the maximum number of entries the cache can store.
Example:
capacity = 3
The cache can store at most three key-value pairs.
When the cache becomes full and we insert a new key,
we must remove the least recently used key.
IMPORTANT:
Least Recently Used means:
The key that has not been accessed or updated for the longest time.
The cache must support three operations:
1. INITIALIZATION
LRUCache(capacity)
Creates a new cache with the given capacity.
2. GET
get(key)
If the key exists:
Return its value.
Make that key the most recently used key.
If the key does not exist:
Return -1.
3. PUT
put(key, value)
If the key already exists:
Update its value.
Make that key the most recently used key.
If the key does not exist:
Insert a new key-value pair.
Make the new key the most recently used key.
If inserting the new key makes the cache exceed its capacity:
Remove the least recently used key.
IMPORTANT:
Both get() and put() must run in O(1) AVERAGE TIME.
In simple words:
We need to find, update, insert, move, and remove cache entries
without searching through all the entries.
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
EXAMPLE 1: BASIC CACHE OPERATIONS
Capacity:
2
Operations:
put(1, 10)
put(2, 20)
get(1)
put(3, 30)
get(2)
get(3)
Output:
None
None
10
None
-1
30
Explanation:
Operation 1:
put(1, 10)
Cache:
[1:10]
Key 1 is the most recently used key.
Operation 2:
put(2, 20)
Cache:
[2:20] -> [1:10]
Key 2 was inserted most recently.
Key 1 is now the least recently used.
Operation 3:
get(1)
Output:
10
Cache:
[1:10] -> [2:20]
Key 1 was accessed.
Therefore, it becomes the most recently used key.
Operation 4:
put(3, 30)
The cache already contains two entries.
Capacity = 2.
We must remove the least recently used key.
Key 2 is the least recently used.
Remove:
2 -> 20
Insert:
3 -> 30
Cache:
[3:30] -> [1:10]
Operation 5:
get(2)
Output:
-1
Why?
Key 2 was removed during eviction.
Operation 6:
get(3)
Output:
30
Why?
Key 3 still exists in the cache.
IMPORTANT:
The first item in our displayed cache is the MOST RECENTLY USED.
The last item is the LEAST RECENTLY USED.
EXAMPLE 2: UPDATING AN EXISTING KEY
Capacity:
2
Operations:
put(1, 10)
put(2, 20)
put(1, 100)
get(1)
Output:
None
None
None
100
Explanation:
First:
put(1, 10)
Cache:
[1:10]
Second:
put(2, 20)
Cache:
[2:20] -> [1:10]
Third:
put(1, 100)
Key 1 already exists.
We do not create another node.
We update its existing value.
Old value:
10
New value:
100
We also move key 1 to the most recently used position.
Cache:
[1:100] -> [2:20]
Fourth:
get(1)
Output:
100
IMPORTANT:
Updating an existing key does not increase the cache size.
EXAMPLE 3: CAPACITY ONE
Capacity:
1
Operations:
put(1, 10)
put(2, 20)
get(1)
get(2)
Output:
None
None
-1
20
Explanation:
The cache can store only one entry.
After:
put(1, 10)
Cache:
[1:10]
After:
put(2, 20)
Key 1 must be removed.
Key 2 is inserted.
Cache:
[2:20]
Therefore:
get(1) returns -1.
get(2) returns 20.
3. MY APPROACH: HASH MAP + DOUBLY LINKED LIST
--------------------------------------------------------
I use TWO main data structures:
1. HASH MAP
2. DOUBLY LINKED LIST
WHY DO WE NEED TWO DATA STRUCTURES?
First, understand the two problems we must solve.
PROBLEM 1:
We need to find a key quickly.
Example:
get(50)
We cannot search through every cache entry.
That could take O(N) time.
A HASH MAP solves this problem.
Python dictionary:
cache = {}
It allows us to find a key in O(1) average time.
PROBLEM 2:
We need to remember which key was used most recently.
Example:
[3:30] -> [1:10] -> [2:20]
This order means:
Key 3 is most recently used.
Key 2 is least recently used.
When a key is accessed, we must move it to the front.
When the cache is full, we must remove the last key.
A DOUBLY LINKED LIST solves this problem.
WHAT DOES EACH DATA STRUCTURE DO?
HASH MAP:
- Finds a key quickly.
- Stores the key and its corresponding node.
- Allows us to access a node directly.
DOUBLY LINKED LIST:
- Maintains the order of recent use.
- Moves a node to the front.
- Removes a node from the middle.
- Removes the least recently used node from the end.
IMPORTANT:
The hash map and linked list work together.
HASH MAP = FAST LOOKUP.
DOUBLY LINKED LIST = FAST ORDER MANAGEMENT.
WHY NOT USE ONLY A HASH MAP?
--------------------------------------------------------
A hash map can find a key quickly.
However, it does not remember which key was used least recently.
It does not automatically maintain LRU order.
WHY NOT USE ONLY A LINKED LIST?
--------------------------------------------------------
A linked list can maintain the order of recent use.
However, finding a particular key requires searching the list.
That takes O(N) time.
OUR SOLUTION:
--------------------------------------------------------
We combine both structures.
The hash map finds the node.
The doubly linked list moves or removes that node.
This allows get() and put() to run in O(1) average time.
4. UNDERSTANDING THE DOUBLY LINKED LIST
--------------------------------------------------------
A linked list is a collection of nodes connected together.
Each node stores information and references to other nodes.
A DOUBLY linked list has two references:
prev:
Points to the previous node.
next:
Points to the next node.
Example:
A <-> B <-> C
Node B contains:
prev = A
next = C
This allows us to move in both directions.
OUR LRU LINKED LIST:
--------------------------------------------------------
head <-> MOST RECENT <-> ... <-> LEAST RECENT <-> tail
We use two special nodes:
head
tail
They are called DUMMY NODES.
IMPORTANT:
Dummy nodes do not represent real cache entries.
They make insertion and removal easier.
HEAD:
head.next points to the most recently used node.
TAIL:
tail.prev points to the least recently used node.
Example:
head <-> [2:20] <-> [1:10] <-> [3:30] <-> tail
Most recently used:
Key 2
Least recently used:
Key 3
If we need to evict a key:
We remove tail.prev.
WHY?
Because tail.prev is always the least recently used node.
WHY DO WE USE DUMMY NODES?
--------------------------------------------------------
Without dummy nodes, we would need special cases when:
- The list is empty.
- We insert the first node.
- We remove the last node.
- We remove the only real node.
Dummy head and tail make these operations easier.
An empty list looks like:
head <-> tail
A list with one real node looks like:
head <-> [1:10] <-> tail
5. PYTHON SOLUTION
--------------------------------------------------------
"""
# Create a node for each key-value pair.
class Node:
    def __init__(self, key: int, value: int):
        # Store the key inside the node.
        self.key = key
        # Store the value inside the node.
        self.value = value
        # Reference to the previous node.
        self.prev = None
        # Reference to the next node.
        self.next = None
class LRUCache:
    def __init__(self, capacity: int):
        # Store the maximum number of entries.
        self.capacity = capacity
        # Create a hash map.
        # Key = cache key.
        # Value = corresponding linked-list node.
        self.cache = {}
        # Create dummy head and tail nodes.
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        # Connect the empty linked list.
        self.head.next = self.tail
        self.tail.prev = self.head
    def _remove(self, node: Node) -> None:
        # Get the node before the target node.
        previous_node = node.prev
        # Get the node after the target node.
        next_node = node.next
        # Connect the previous node to the next node.
        previous_node.next = next_node
        # Connect the next node to the previous node.
        next_node.prev = previous_node
    def _insert_at_head(self, node: Node) -> None:
        # Get the current first node.
        first_node = self.head.next
        # Connect the new node to the current first node.
        node.next = first_node
        # Connect the new node to the dummy head.
        node.prev = self.head
        # Make the old first node point back to the new node.
        first_node.prev = node
        # Make the dummy head point to the new node.
        self.head.next = node
    def get(self, key: int) -> int:
        # Check whether the key exists in the hash map.
        if key not in self.cache:
            # Return -1 if the key does not exist.
            return -1
        # Get the corresponding node directly from the hash map.
        node = self.cache[key]
        # Remove the node from its current position.
        self._remove(node)
        # Move the node to the most recently used position.
        self._insert_at_head(node)
        # Return the value stored inside the node.
        return node.value
    def put(self, key: int, value: int) -> None:
        # Check whether the key already exists.
        if key in self.cache:
            # Get the existing node.
            node = self.cache[key]
            # Update its value.
            node.value = value
            # Remove it from its old position.
            self._remove(node)
            # Move it to the most recently used position.
            self._insert_at_head(node)
        else:
            # Check whether the cache is already full.
            if len(self.cache) == self.capacity:
                # Get the least recently used node.
                least_recent_node = self.tail.prev
                # Remove its key from the hash map.
                del self.cache[least_recent_node.key]
                # Remove its node from the linked list.
                self._remove(least_recent_node)
            # Create a new node.
            new_node = Node(key, value)
            # Add the new node to the hash map.
            self.cache[key] = new_node
            # Insert the new node at the most recently used position.
            self._insert_at_head(new_node)
"""
6. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
A. CREATE THE NODE CLASS
--------------------------------------------------------
class Node:
Creates a class called Node.
A node represents one cache entry.
Example:
key = 1
value = 100
The node represents:
1 -> 100
def __init__(self, key: int, value: int):
This is the constructor.
Python automatically calls __init__ when we create a new node.
Example:
node = Node(1, 100)
self:
Refers to the current node object.
key:
The key we want to store.
value:
The value connected to that key.
self.key = key
Stores the key inside the node.
Example:
self.key = 1
self.value = value
Stores the value inside the node.
Example:
self.value = 100
self.prev = None
Creates a reference to the previous node.
Initially, the node is not connected to another node.
Therefore:
prev = None
self.next = None
Creates a reference to the next node.
Initially:
next = None
IMPORTANT:
Each real node stores four things:
1. key
2. value
3. prev
4. next
WHY DO WE STORE THE KEY INSIDE THE NODE?
--------------------------------------------------------
Because we need the key when evicting the least recently used node.
Example:
tail.prev gives us the least recently used node.
But we must also remove its key from the hash map.
We can access that key using:
least_recent_node.key
Without storing the key inside the node, we would not have
a direct way to identify which map entry must be deleted.
B. CREATE THE LRU CACHE
--------------------------------------------------------
class LRUCache:
Creates the LRUCache class.
This class manages:
- The hash map.
- The doubly linked list.
- The get operation.
- The put operation.
def __init__(self, capacity: int):
Initializes a new LRU cache.
capacity:
The maximum number of real cache entries.
Example:
cache = LRUCache(2)
This creates a cache that can store at most two entries.
self.capacity = capacity
Stores the maximum capacity.
Example:
capacity = 2
Therefore:
self.capacity = 2
self.cache = {}
Creates an empty Python dictionary.
We use it as our hash map.
IMPORTANT:
The dictionary stores:
KEY:
The cache key.
VALUE:
The linked-list node representing that key.
Example:
self.cache = {
    1: node1,
    2: node2
}
This means:
Key 1 points to node1.
Key 2 points to node2.
WHY DO WE STORE NODES INSTEAD OF VALUES?
--------------------------------------------------------
Imagine:
self.cache = {
    1: 100
}
We can find the value 100 quickly.
But we also need to move the corresponding linked-list node.
If the map stores only the value, we would need to search
the linked list to find that node.
That search would take O(N).
Instead:
self.cache = {
    1: node1
}
Now we get the node directly.
We can remove it and insert it at the head in O(1).
C. CREATE THE DUMMY HEAD AND TAIL
--------------------------------------------------------
self.head = Node(0, 0)
Creates a dummy head node.
The values 0 and 0 are not real cache data.
They are only used to simplify linked-list operations.
self.tail = Node(0, 0)
Creates a dummy tail node.
It also does not represent a real cache entry.
self.head.next = self.tail
Makes head point forward to tail.
self.tail.prev = self.head
Makes tail point backward to head.
The empty linked list now looks like:
head <-> tail
IMPORTANT:
The head and tail are not stored in the hash map.
They are not counted as cache entries.
The cache size is calculated using:
len(self.cache)
D. UNDERSTAND THE REMOVE METHOD
--------------------------------------------------------
def _remove(self, node: Node) -> None:
Creates a helper method called _remove.
It receives a node that is already inside the linked list.
node:
The node we want to remove.
-> None:
Means this method does not return a value.
WHY DOES THE METHOD START WITH AN UNDERSCORE?
--------------------------------------------------------
The underscore indicates that this is an internal helper method.
It is mainly used by other methods inside LRUCache.
previous_node = node.prev
Gets the node immediately before the target node.
Example:
A <-> B <-> C
If node is B:
previous_node = A
next_node = node.next
Gets the node immediately after the target node.
Example:
A <-> B <-> C
If node is B:
next_node = C
previous_node.next = next_node
Makes the previous node point directly to the next node.
Before:
A <-> B <-> C
After this line:
A -> C
next_node.prev = previous_node
Makes the next node point backward to the previous node.
The final list becomes:
A <-> C
Node B is now disconnected.
WHY IS THIS O(1)?
--------------------------------------------------------
We already have a direct reference to the node.
We also have its previous and next references.
We do not search for the node.
We only update a fixed number of references.
Therefore:
Time complexity = O(1)
IMPORTANT:
This method does not remove the node from the hash map.
It only changes the linked list.
When evicting a node, we must separately remove its key
from the hash map.
E. UNDERSTAND THE INSERT AT HEAD METHOD
--------------------------------------------------------
def _insert_at_head(self, node: Node) -> None:
Creates a helper method.
Its job is to insert a node immediately after head.
This position represents:
MOST RECENTLY USED.
first_node = self.head.next
Gets the current first real node.
Example:
head <-> A <-> B <-> tail
first_node = A
node.next = first_node
Makes the new node point forward to A.
node.prev = self.head
Makes the new node point backward to head.
first_node.prev = node
Makes A point backward to the new node.
self.head.next = node
Makes head point forward to the new node.
The final structure becomes:
head <-> NEW NODE <-> A <-> B <-> tail
IMPORTANT:
The new node is now the most recently used node.
WHY DO WE INSERT AT THE HEAD?
--------------------------------------------------------
Because the head represents the most recently used side.
Every time we:
- Insert a new key.
- Successfully get an existing key.
- Update an existing key.
We move that key to the head.
WHY IS THIS O(1)?
--------------------------------------------------------
We do not search for a position.
The head gives us the insertion position directly.
We only update a fixed number of references.
Therefore:
Time complexity = O(1)
F. UNDERSTAND THE GET METHOD
--------------------------------------------------------
def get(self, key: int) -> int:
Creates the get operation.
key:
The key we want to find.
-> int:
The method returns an integer.
if key not in self.cache:
Checks whether the key exists in the hash map.
Example:
self.cache = {
    1: node1,
    2: node2
}
If we call:
get(3)
Python checks:
3 in self.cache
Result:
False
return -1
If the key does not exist, return -1.
IMPORTANT:
A missing key does not change the cache order.
node = self.cache[key]
If the key exists, get its corresponding node.
Example:
node = self.cache[1]
This gives us node1 directly.
We do not search the linked list.
self._remove(node)
Removes the node from its current position.
Example:
Before:
head <-> [2:20] <-> [1:10] <-> tail
We call:
get(1)
The node [1:10] is removed from its current position.
self._insert_at_head(node)
Moves the node to the front.
After:
head <-> [1:10] <-> [2:20] <-> tail
Key 1 is now the most recently used key.
return node.value
Returns the value stored inside the node.
Example:
node.value = 10
Therefore:
get(1) returns 10.
IMPORTANT:
A successful get changes the usage order.
A successful get does not change:
- The key.
- The value.
- The number of cache entries.
It only changes the position of the node.
G. UNDERSTAND THE PUT METHOD
--------------------------------------------------------
def put(self, key: int, value: int) -> None:
Creates the put operation.
It receives:
key = The key to insert or update.
value = The value connected to the key.
-> None:
The method does not return a value.
IMPORTANT:
The method has TWO main situations:
SITUATION 1:
The key already exists.
SITUATION 2:
The key does not exist.
SITUATION 1: KEY ALREADY EXISTS
--------------------------------------------------------
if key in self.cache:
Checks whether the key is already in the hash map.
Example:
self.cache = {
    1: node1,
    2: node2
}
If we call:
put(1, 100)
The condition is True.
node = self.cache[key]
Gets the existing node.
Example:
node = self.cache[1]
node.value = value
Updates the value inside the existing node.
Before:
Key = 1
Value = 10
After:
Key = 1
Value = 100
IMPORTANT:
We do not create another node.
We update the existing node.
self._remove(node)
Removes the existing node from its current position.
self._insert_at_head(node)
Moves the updated node to the most recently used position.
WHY?
Because updating a key counts as using it.
Example:
Before:
head <-> [2:20] <-> [1:10] <-> tail
Call:
put(1, 100)
After:
head <-> [1:100] <-> [2:20] <-> tail
The value changes.
The position changes.
The cache size remains the same.
SITUATION 2: KEY DOES NOT EXIST
--------------------------------------------------------
else:
This block runs when the key is not in the hash map.
We need to insert a new node.
However, before inserting it, we must check whether the
cache already has its maximum number of entries.
if len(self.cache) == self.capacity:
len(self.cache)
Returns the number of entries in the hash map.
Example:
self.cache = {
    1: node1,
    2: node2
}
len(self.cache) = 2
If:
self.capacity = 2
Then:
2 == 2
Result:
True
The cache is full.
IMPORTANT:
We check the hash map size because it contains only real
cache entries.
The dummy head and tail are not included.
least_recent_node = self.tail.prev
Gets the node immediately before the dummy tail.
That node is always the least recently used node.
Example:
head <-> [2:20] <-> [1:10] <-> tail
self.tail.prev = [1:10]
Therefore:
least_recent_node = [1:10]
del self.cache[least_recent_node.key]
Removes the least recently used key from the hash map.
Example:
least_recent_node.key = 1
The operation becomes:
del self.cache[1]
Now key 1 is no longer in the map.
IMPORTANT:
We must remove the map entry.
Otherwise, the map would still point to a node that
we are removing from the linked list.
self._remove(least_recent_node)
Removes the least recently used node from the linked list.
Now both structures no longer contain that entry.
new_node = Node(key, value)
Creates the new node.
Example:
put(3, 30)
Creates:
new_node = Node(3, 30)
The node stores:
key = 3
value = 30
prev = None
next = None
self.cache[key] = new_node
Adds the new node to the hash map.
Example:
self.cache[3] = new_node
Now the map can find key 3 directly.
self._insert_at_head(new_node)
Inserts the new node at the front of the linked list.
The new key becomes the most recently used key.
IMPORTANT:
The cache now contains the new key and has not exceeded
its capacity.
8. COMPLETE DRY RUN
--------------------------------------------------------
Input:
capacity = 2
INITIAL STATE:
--------------------------------------------------------
self.capacity = 2
self.cache = {}
Linked list:
head <-> tail
Number of entries:
0
OPERATION 1:
--------------------------------------------------------
put(1, 10)
STEP 1:
Check whether key 1 exists.
if key in self.cache
Current map:
{}
Key 1 does not exist.
Go to the else block.
STEP 2:
Check whether the cache is full.
len(self.cache) == self.capacity
0 == 2
FALSE.
The cache is not full.
STEP 3:
Create a new node.
new_node = Node(1, 10)
Node:
key = 1
value = 10
STEP 4:
Add the node to the hash map.
self.cache[1] = new_node
Map:
{1: node1}
STEP 5:
Insert the node at the head.
Linked list:
head <-> [1:10] <-> tail
FINAL STATE:
MRU [1:10] LRU
Number of entries:
1
OPERATION 2:
--------------------------------------------------------
put(2, 20)
STEP 1:
Check whether key 2 exists.
Key 2 does not exist.
STEP 2:
Check whether the cache is full.
len(self.cache) == self.capacity
1 == 2
FALSE.
The cache is not full.
STEP 3:
Create node:
Node(2, 20)
STEP 4:
Add it to the map.
Map:
{
    1: node1,
    2: node2
}
STEP 5:
Insert it at the head.
Linked list:
head <-> [2:20] <-> [1:10] <-> tail
FINAL STATE:
MRU [2:20] -> [1:10] LRU
Number of entries:
2
The cache is now full.
OPERATION 3:
--------------------------------------------------------
get(1)
STEP 1:
Check whether key 1 exists.
Key 1 exists.
STEP 2:
Get its node.
node = self.cache[1]
We get node1 directly.
STEP 3:
Remove node1 from the linked list.
Before:
head <-> [2:20] <-> [1:10] <-> tail
After removing node1:
head <-> [2:20] <-> tail
STEP 4:
Insert node1 at the head.
After:
head <-> [1:10] <-> [2:20] <-> tail
STEP 5:
Return the value.
node.value = 10
Output:
10
FINAL STATE:
MRU [1:10] -> [2:20] LRU
IMPORTANT:
Key 1 is now most recently used.
Key 2 is now least recently used.
OPERATION 4:
--------------------------------------------------------
put(3, 30)
This operation is especially important.
We will insert a new key into a full cache.
STEP 1:
Check whether key 3 exists.
Key 3 does not exist.
Go to the else block.
STEP 2:
Check whether the cache is full.
len(self.cache) == self.capacity
2 == 2
TRUE.
The cache is full.
STEP 3:
Find the least recently used node.
least_recent_node = self.tail.prev
Current list:
head <-> [1:10] <-> [2:20] <-> tail
tail.prev is:
[2:20]
Therefore:
least_recent_node = node2
STEP 4:
Remove key 2 from the hash map.
del self.cache[2]
Map becomes:
{
    1: node1
}
STEP 5:
Remove node2 from the linked list.
Before:
head <-> [1:10] <-> [2:20] <-> tail
After:
head <-> [1:10] <-> tail
STEP 6:
Create the new node.
new_node = Node(3, 30)
STEP 7:
Add it to the hash map.
self.cache[3] = new_node
Map:
{
    1: node1,
    3: node3
}
STEP 8:
Insert the new node at the head.
Linked list:
head <-> [3:30] <-> [1:10] <-> tail
FINAL STATE:
MRU [3:30] -> [1:10] LRU
Number of entries:
2
IMPORTANT:
Key 2 was evicted.
Why?
Because it was the least recently used key.
OPERATION 5:
--------------------------------------------------------
get(2)
STEP 1:
Check whether key 2 exists.
Current map:
{
    1: node1,
    3: node3
}
Key 2 does not exist.
STEP 2:
Return -1.
Output:
-1
The linked list does not change.
OPERATION 6:
--------------------------------------------------------
put(1, 100)
STEP 1:
Check whether key 1 exists.
Key 1 exists.
STEP 2:
Get the existing node.
node = self.cache[1]
STEP 3:
Update its value.
node.value = 100
Old value:
10
New value:
100
STEP 4:
Remove the node from its current position.
STEP 5:
Insert it at the head.
Before:
head <-> [3:30] <-> [1:100] <-> tail
After:
head <-> [1:100] <-> [3:30] <-> tail
FINAL STATE:
MRU [1:100] -> [3:30] LRU
Number of entries:
2
IMPORTANT:
The cache size did not increase.
We updated an existing node.
FINAL DRY RUN SUMMARY:
--------------------------------------------------------
Operation        Result        Cache Order (MRU -> LRU)
put(1, 10)        None          [1:10]
put(2, 20)        None          [2:20] -> [1:10]
get(1)            10            [1:10] -> [2:20]
put(3, 30)        None          [3:30] -> [1:10]
get(2)            -1            [3:30] -> [1:10]
put(1, 100)       None          [1:100] -> [3:30]
9. WHY DO WE USE A DOUBLY LINKED LIST?
--------------------------------------------------------
A doubly linked list stores two references in every node:
prev:
Previous node.
next:
Next node.
Example:
A <-> B <-> C
If we already have a reference to node B, we can remove it
without searching the list.
We simply connect:
A.next = C
C.prev = A
Result:
A <-> C
This takes O(1) time.
WHY IS THIS IMPORTANT FOR LRU?
--------------------------------------------------------
When get(2) is called, key 2 might be in the middle of the list.
We must:
1. Find its node.
2. Remove it from the middle.
3. Insert it at the head.
The hash map gives us the node directly.
The doubly linked list lets us remove it directly.
A singly linked list would not have a previous reference.
We would need to search for the previous node.
That could take O(N).
The doubly linked list avoids this search.
10. WHY DO WE USE A HASH MAP?
--------------------------------------------------------
A hash map stores key-value pairs.
In Python, a dictionary is a hash map.
Example:
cache = {
    1: node1,
    2: node2,
    3: node3
}
If we want key 2:
node = cache[2]
The dictionary gives us the corresponding node in O(1) average time.
WITHOUT A HASH MAP:
--------------------------------------------------------
Suppose our linked list contains:
head <-> [1:10] <-> [2:20] <-> [3:30] <-> tail
We want key 3.
We might need to:
1. Start at the first node.
2. Check key 1.
3. Move to the next node.
4. Check key 2.
5. Move to the next node.
6. Find key 3.
This is a search through the linked list.
Worst-case time:
O(N)
WITH A HASH MAP:
--------------------------------------------------------
We directly access:
cache[3]
The hash map gives us node3.
Average time:
O(1)
IMPORTANT:
The hash map does not maintain the LRU order.
The linked list maintains the LRU order.
11. TIME COMPLEXITY
--------------------------------------------------------
The required operations are:
get(key):
O(1) average time.
put(key, value):
O(1) average time.
Let's understand why.
A. GET OPERATION
--------------------------------------------------------
Code:
if key not in self.cache:
Dictionary membership check.
Average time:
O(1)
Code:
node = self.cache[key]
Dictionary lookup.
Average time:
O(1)
Code:
self._remove(node)
A fixed number of linked-list pointer updates.
Time:
O(1)
Code:
self._insert_at_head(node)
A fixed number of linked-list pointer updates.
Time:
O(1)
Code:
return node.value
Returns one stored value.
Time:
O(1)
TOTAL GET TIME:
O(1) + O(1) + O(1) + O(1)
GET:
O(1) AVERAGE TIME.
B. PUT OPERATION
--------------------------------------------------------
There are two situations.
SITUATION 1:
The key already exists.
1. Find the node in the hash map.
2. Update the value.
3. Remove the node.
4. Insert it at the head.
Each operation takes O(1) average time.
Total:
O(1) average time.
SITUATION 2:
The key does not exist.
1. Check whether the key exists in the map.
2. Check the current cache size.
3. If full, access tail.prev.
4. Remove the old key from the map.
5. Remove the old node from the list.
6. Create a new node.
7. Add the new node to the map.
8. Insert the new node at the head.
Each operation takes O(1) average time.
Total:
O(1) average time.
IMPORTANT:
We do not search the linked list.
We do not move through all the cache entries.
We use direct references.
Therefore:
PUT:
O(1) AVERAGE TIME.
WHY DO WE SAY AVERAGE?
--------------------------------------------------------
Python dictionaries use hash tables.
Their lookup, insertion, and deletion are O(1) on average.
In unusual cases involving many hash collisions,
a dictionary operation can take longer.
That is why the standard complexity statement is:
GET:
O(1) average.
PUT:
O(1) average.
12. SPACE COMPLEXITY
--------------------------------------------------------
O(N)
Where:
N = Maximum cache capacity.
Let's understand.
A. HASH MAP SPACE
--------------------------------------------------------
The hash map stores one entry for every real cache entry.
If capacity = 3:
The map can contain at most three entries.
Therefore:
Hash map space = O(N)
B. DOUBLY LINKED LIST SPACE
--------------------------------------------------------
The linked list stores one node for every real cache entry.
If capacity = 3:
It can contain at most three real nodes.
Therefore:
Linked list space = O(N)
C. DUMMY NODES
--------------------------------------------------------
We also create:
head
tail
These are always two extra nodes.
Their number does not increase with the cache capacity.
Therefore:
Dummy-node space = O(1)
TOTAL SPACE:
Hash map = O(N)
Linked list = O(N)
Dummy nodes = O(1)
Overall:
SPACE COMPLEXITY = O(N)
IMPORTANT:
The hash map and linked list both refer to the same real nodes.
We do not create two separate copies of every node.
13. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: CAPACITY ONE
Input:
capacity = 1
Operations:
put(1, 10)
put(2, 20)
get(1)
get(2)
Expected:
None
None
-1
20
Reason:
The cache can store only one entry.
When key 2 is inserted, key 1 must be evicted.
EDGE CASE 2: GET A MISSING KEY
Input:
capacity = 2
Operation:
get(99)
Expected:
-1
Reason:
Key 99 does not exist in the hash map.
EDGE CASE 3: UPDATE AN EXISTING KEY
Input:
capacity = 2
Operations:
put(1, 10)
put(1, 100)
get(1)
Expected:
None
None
100
Reason:
The existing node is updated.
A second node is not created.
EDGE CASE 4: GET CHANGES THE RECENT-USE ORDER
Input:
capacity = 2
Operations:
put(1, 10)
put(2, 20)
get(1)
put(3, 30)
Expected:
Key 2 is evicted.
Reason:
get(1) makes key 1 the most recently used.
Key 2 becomes the least recently used.
EDGE CASE 5: UPDATE CHANGES THE RECENT-USE ORDER
Input:
capacity = 2
Operations:
put(1, 10)
put(2, 20)
put(1, 100)
put(3, 30)
Expected:
Key 2 is evicted.
Reason:
Updating key 1 makes it the most recently used.
EDGE CASE 6: INSERT INTO A FULL CACHE
Input:
capacity = 2
Operations:
put(1, 10)
put(2, 20)
put(3, 30)
Expected cache order:
[3:30] -> [2:20]
Key 1 is evicted.
Reason:
Key 1 was the least recently used.
EDGE CASE 7: REPEATED GET OPERATIONS
Input:
capacity = 2
Operations:
put(1, 10)
put(2, 20)
get(1)
get(1)
get(2)
Expected outputs:
None
None
10
10
20
Reason:
Every successful get makes its key most recently used.
EDGE CASE 8: REPEATED UPDATES
Input:
capacity = 2
Operations:
put(1, 10)
put(1, 20)
put(1, 30)
get(1)
Expected:
30
Reason:
The same node is updated repeatedly.
The cache still contains only one entry.
EDGE CASE 9: EVICT AFTER ACCESSING THE OLDEST KEY
Input:
capacity = 3
Operations:
put(1, 10)
put(2, 20)
put(3, 30)
get(1)
put(4, 40)
Expected:
Key 2 is evicted.
Reason:
Before get(1):
[3:30] -> [2:20] -> [1:10]
After get(1):
[1:10] -> [3:30] -> [2:20]
Key 2 is now least recently used.
When key 4 is inserted, key 2 is removed.
14. MY OWN TEST CASES
--------------------------------------------------------
TEST 1: BASIC INSERTION AND RETRIEVAL
Capacity:
2
Operations:
put(1, 10)
put(2, 20)
get(1)
Expected:
None, None, 10
TEST 2: LEAST RECENTLY USED EVICTION
Capacity:
2
Operations:
put(1, 10)
put(2, 20)
get(1)
put(3, 30)
get(2)
get(3)
Expected:
None, None, 10, None, -1, 30
TEST 3: UPDATE EXISTING KEY
Capacity:
2
Operations:
put(1, 10)
put(1, 100)
get(1)
Expected:
None, None, 100
TEST 4: CAPACITY ONE
Capacity:
1
Operations:
put(1, 10)
put(2, 20)
get(1)
get(2)
Expected:
None, None, -1, 20
TEST 5: REPEATED ACCESS CHANGES ORDER
Capacity:
2
Operations:
put(1, 10)
put(2, 20)
get(1)
put(3, 30)
get(1)
get(2)
get(3)
Expected:
None, None, 10, None, 10, -1, 30
TEST 6: MISSING KEY
Capacity:
2
Operations:
get(99)
Expected:
-1
TEST 7: UPDATE MAKES KEY MOST RECENT
Capacity:
2
Operations:
put(1, 10)
put(2, 20)
put(1, 100)
put(3, 30)
get(1)
get(2)
Expected:
None, None, None, None, 100, -1
TEST 8: CAPACITY THREE
Capacity:
3
Operations:
put(1, 10)
put(2, 20)
put(3, 30)
get(1)
put(4, 40)
get(2)
get(3)
get(4)
Expected:
None, None, None, 10, None, -1, 30, 40
TEST 9: REPEATED UPDATES
Capacity:
2
Operations:
put(1, 10)
put(1, 20)
put(1, 30)
get(1)
Expected:
None, None, None, 30
TEST 10: MULTIPLE EVICTIONS
Capacity:
2
Operations:
put(1, 10)
put(2, 20)
put(3, 30)
put(4, 40)
get(1)
get(2)
get(3)
get(4)
Expected:
None, None, None, None, -1, -1, 30, 40
15. MY LEARNING CHECKLIST
--------------------------------------------------------
[ ] I understand what an LRU Cache is.
[ ] I understand what Least Recently Used means.
[ ] I understand what cache capacity means.
[ ] I understand the get(key) operation.
[ ] I understand the put(key, value) operation.
[ ] I understand why a successful get changes the order.
[ ] I understand why updating an existing key changes the order.
[ ] I understand why a new key is inserted at the head.
[ ] I understand why the least recently used node is tail.prev.
[ ] I understand what a node is.
[ ] I understand what key and value store.
[ ] I understand what prev and next store.
[ ] I understand how a doubly linked list works.
[ ] I understand what dummy head and tail nodes are.
[ ] I understand why the dummy nodes are not real cache entries.
[ ] I understand how a Python dictionary works as a hash map.
[ ] I understand why the hash map stores node references.
[ ] I understand why a hash map alone cannot maintain LRU order.
[ ] I understand why a linked list alone cannot find keys in O(1).
[ ] I understand why we combine the two data structures.
[ ] I understand how self.capacity works.
[ ] I understand how self.cache works.
[ ] I understand how the empty linked list is connected.
[ ] I understand how _remove() works.
[ ] I understand how _insert_at_head() works.
[ ] I understand how get() finds a node.
[ ] I understand why get() moves a node to the head.
[ ] I understand how put() updates an existing node.
[ ] I understand how put() creates a new node.
[ ] I understand how len(self.cache) works.
[ ] I understand how the cache detects that it is full.
[ ] I understand why tail.prev identifies the least recent node.
[ ] I understand why eviction removes from both structures.
[ ] I understand why we store the key inside each node.
[ ] I understand why the cache does not exceed its capacity.
[ ] I can dry-run get() for an existing key.
[ ] I can dry-run get() for a missing key.
[ ] I can dry-run put() for an existing key.
[ ] I can dry-run put() for a new key.
[ ] I can dry-run put() when the cache is full.
[ ] I understand why get() is O(1) average.
[ ] I understand why put() is O(1) average.
[ ] I understand why space complexity is O(N).
[ ] I can implement the solution without looking at the code.
========================================================
FINAL ENGINEERING UNDERSTANDING
========================================================
The most important idea in this problem is that two data
structures solve two different problems.
HASH MAP:
Find the node quickly.
DOUBLY LINKED LIST:
Maintain the order of recent use and move nodes quickly.
When get() is called:
1. Find the node using the hash map.
2. Move it to the head.
3. Return its value.
When put() is called:
1. If the key exists, update its node and move it to the head.
2. If the key is new and the cache is full, remove tail.prev.
3. Insert the new node at the head.
This combination gives us:
GET:
O(1) AVERAGE TIME.
PUT:
O(1) AVERAGE TIME.
SPACE:
O(N).
========================================================
"""
# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------
def run_tests():
    test_cases = [
        {
            "name": "Basic insertion and retrieval",
            "capacity": 2,
            "operations": [
                ("put", 1, 10),
                ("put", 2, 20),
                ("get", 1)
            ],
            "expected": [None, None, 10]
        },
        {
            "name": "Least recently used eviction",
            "capacity": 2,
            "operations": [
                ("put", 1, 10),
                ("put", 2, 20),
                ("get", 1),
                ("put", 3, 30),
                ("get", 2),
                ("get", 3)
            ],
            "expected": [None, None, 10, None, -1, 30]
        },
        {
            "name": "Update existing key",
            "capacity": 2,
            "operations": [
                ("put", 1, 10),
                ("put", 1, 100),
                ("get", 1)
            ],
            "expected": [None, None, 100]
        },
        {
            "name": "Capacity one",
            "capacity": 1,
            "operations": [
                ("put", 1, 10),
                ("put", 2, 20),
                ("get", 1),
                ("get", 2)
            ],
            "expected": [None, None, -1, 20]
        },
        {
            "name": "Repeated access changes order",
            "capacity": 2,
            "operations": [
                ("put", 1, 10),
                ("put", 2, 20),
                ("get", 1),
                ("put", 3, 30),
                ("get", 1),
                ("get", 2),
                ("get", 3)
            ],
            "expected": [None, None, 10, None, 10, -1, 30]
        },
        {
            "name": "Missing key",
            "capacity": 2,
            "operations": [
                ("get", 99)
            ],
            "expected": [-1]
        },
        {
            "name": "Update makes key most recent",
            "capacity": 2,
            "operations": [
                ("put", 1, 10),
                ("put", 2, 20),
                ("put", 1, 100),
                ("put", 3, 30),
                ("get", 1),
                ("get", 2)
            ],
            "expected": [None, None, None, None, 100, -1]
        },
        {
            "name": "Capacity three",
            "capacity": 3,
            "operations": [
                ("put", 1, 10),
                ("put", 2, 20),
                ("put", 3, 30),
                ("get", 1),
                ("put", 4, 40),
                ("get", 2),
                ("get", 3),
                ("get", 4)
            ],
            "expected": [None, None, None, 10, None, -1, 30, 40]
        },
        {
            "name": "Repeated updates",
            "capacity": 2,
            "operations": [
                ("put", 1, 10),
                ("put", 1, 20),
                ("put", 1, 30),
                ("get", 1)
            ],
            "expected": [None, None, None, 30]
        },
        {
            "name": "Multiple evictions",
            "capacity": 2,
            "operations": [
                ("put", 1, 10),
                ("put", 2, 20),
                ("put", 3, 30),
                ("put", 4, 40),
                ("get", 1),
                ("get", 2),
                ("get", 3),
                ("get", 4)
            ],
            "expected": [None, None, None, None, -1, -1, 30, 40]
        }
    ]
    passed = 0
    print("LRU CACHE - TEST RESULTS")
    print("----------------------------------------------")
    for test in test_cases:
        cache = LRUCache(test["capacity"])
        actual = []
        for operation in test["operations"]:
            if operation[0] == "put":
                _, key, value = operation
                actual.append(cache.put(key, value))
            else:
                _, key = operation
                actual.append(cache.get(key))
        expected = test["expected"]
        print("Test:", test["name"])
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