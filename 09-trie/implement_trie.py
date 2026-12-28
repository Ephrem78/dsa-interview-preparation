"""
========================================================
PROBLEM: IMPLEMENT TRIE (PREFIX TREE)
TOPIC: TRIE / PREFIX TREE
APPROACH: ARRAY-BASED TRIE
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
A Trie is a tree data structure used to store and search
strings efficiently.
It is also called a Prefix Tree.
A Trie stores words character by character.
Each node represents a character.
A node can have up to 26 children when we store
lowercase English letters from 'a' to 'z'.
IMPORTANT:
A Trie does not store complete words directly inside
every node.
Instead, characters are connected through child nodes.
Each node also has a boolean variable called isEnd.
isEnd tells us whether a complete word ends at that node.
IMPLEMENT THE FOLLOWING OPERATIONS:
1. Trie()
   Initializes an empty Trie.
2. insert(word)
   Inserts a word into the Trie.
3. search(word)
   Returns True if the complete word exists in the Trie.
   Otherwise, returns False.
4. startsWith(prefix)
   Returns True if at least one inserted word starts
   with the given prefix.
   Otherwise, returns False.
IMPORTANT DIFFERENCE:
search("app")
Checks whether "app" is a complete inserted word.
startsWith("app")
Checks whether at least one inserted word begins with
"app".
A prefix does not need to be a complete word.
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
["Trie", "insert", "search", "search",
 "startsWith", "insert", "search"]
Arguments:
[[], ["apple"], ["apple"], ["app"],
 ["app"], ["app"], ["app"]]
Output:
[None, None, True, False, True, None, True]
Explanation:
Step 1:
Create a Trie object.
trie = Trie()
The Trie is empty.
Step 2:
Insert "apple".
trie.insert("apple")
The Trie stores:
a -> p -> p -> l -> e
The node representing 'e' is marked as the end
of a complete word.
Step 3:
Search for "apple".
trie.search("apple")
Returns:
True
Because "apple" was inserted.
Step 4:
Search for "app".
trie.search("app")
Returns:
False
Why?
Because the node representing the second 'p'
has not been marked as the end of a word.
Step 5:
Check the prefix "app".
trie.startsWith("app")
Returns:
True
Why?
Because the path for "app" exists in the Trie.
It is a prefix of "apple".
Step 6:
Insert "app".
trie.insert("app")
The existing path is reused.
We only mark the node representing the second 'p'
as the end of a complete word.
Step 7:
Search for "app" again.
trie.search("app")
Returns:
True
Because "app" is now a complete inserted word.
3. MY APPROACH: ARRAY-BASED TRIE
--------------------------------------------------------
I use two classes:
1. TrieNode
2. Trie
A. TRIENODE CLASS
TrieNode represents one node inside the Trie.
Each TrieNode contains:
1. links
   A list containing references to child nodes.
2. R
   The number of possible lowercase English letters.
3. is_end
   A boolean value that tells us whether a word ends
   at the current node.
Example:
links = [None, None, None, ..., None]
There are 26 positions.
Each position represents one lowercase English letter.
Character mapping:
'a' -> index 0
'b' -> index 1
'c' -> index 2
...
'z' -> index 25
We calculate the index using:
ord(ch) - ord('a')
B. TRIE CLASS
Trie manages the complete data structure.
It contains:
root
The root is the starting node of the Trie.
The root does not represent an actual character.
Every inserted word starts from the root.
MY STEPS:
1. Create a TrieNode class.
2. Create a list of 26 empty child references.
3. Create a boolean is_end and initialize it to False.
4. Create methods to check, retrieve, and insert child nodes.
5. Create the Trie class.
6. Initialize the root node.
7. Implement insert().
8. Implement searchPrefix().
9. Implement search().
10. Implement startsWith().
4. PYTHON SOLUTION
--------------------------------------------------------
"""
class TrieNode:
    def __init__(self):
        # Create 26 empty child references
        self.links = [None] * 26
        # Mark whether a complete word ends at this node
        self.is_end = False
    def containsKey(self, ch: str) -> bool:
        # Convert the character into an array index
        index = ord(ch) - ord('a')
        # Check whether a child node exists at this index
        return self.links[index] is not None
    def get(self, ch: str):
        # Convert the character into an array index
        index = ord(ch) - ord('a')
        # Return the child node at this index
        return self.links[index]
    def put(self, ch: str, node) -> None:
        # Convert the character into an array index
        index = ord(ch) - ord('a')
        # Store the child node at this index
        self.links[index] = node
    def setEnd(self) -> None:
        # Mark this node as the end of a complete word
        self.is_end = True
    def isEnd(self) -> bool:
        # Return whether a complete word ends here
        return self.is_end
class Trie:
    def __init__(self):
        # Create the root node of the Trie
        self.root = TrieNode()
    def insert(self, word: str) -> None:
        # Start from the root node
        node = self.root
        # Visit every character in the word
        for ch in word:
            # Create a child node if it does not exist
            if not node.containsKey(ch):
                node.put(ch, TrieNode())
            # Move to the child node
            node = node.get(ch)
        # Mark the final node as the end of a word
        node.setEnd()
    def searchPrefix(self, word: str):
        # Start from the root node
        node = self.root
        # Visit every character in the word
        for ch in word:
            # Check whether the current character exists
            if node.containsKey(ch):
                # Move to the matching child node
                node = node.get(ch)
            else:
                # The required path does not exist
                return None
        # Return the node reached after processing the word
        return node
    def search(self, word: str) -> bool:
        # Find the node representing the complete word
        node = self.searchPrefix(word)
        # A word exists only if its path exists and it ends here
        return node is not None and node.isEnd()
    def startsWith(self, prefix: str) -> bool:
        # Find the node representing the prefix
        node = self.searchPrefix(prefix)
        # A prefix exists if its complete path exists
        return node is not None
"""
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
A. CREATE THE TRIENODE CLASS
--------------------------------------------------------
class TrieNode:
Creates a class called TrieNode.
This class represents one node in the Trie.
Each node stores:
1. References to its child nodes.
2. Whether a complete word ends at this node.
B. INITIALIZE THE TRIENODE
--------------------------------------------------------
def __init__(self):
This is the constructor.
Python automatically calls this method when we create
a new TrieNode object.
Example:
node = TrieNode()
The constructor initializes the node.
C. CREATE THE LINKS LIST
--------------------------------------------------------
self.links = [None] * 26
Creates a list containing 26 None values.
Why 26?
Because the Trie supports lowercase English letters:
a, b, c, ..., z
Each position represents one possible character.
Example:
links = [None, None, None, ..., None]
The list initially contains no child nodes.
IMPORTANT:
None means that no child node exists at that position.
When we insert a character, we create a child node
and store its reference in the corresponding position.
WHY USE A LIST?
Because we can access a child node directly using
its character index.
This avoids searching through all children.
D. INITIALIZE is_end
--------------------------------------------------------
self.is_end = False
Creates a boolean variable.
It tells us whether a complete word ends at this node.
Initially:
is_end = False
Why?
Because a newly created node does not automatically
represent the end of an inserted word.
Example:
Suppose we insert "apple".
The node representing 'e' becomes:
is_end = True
The previous nodes are not marked as word endings
unless another inserted word ends there.
E. UNDERSTAND containsKey()
--------------------------------------------------------
def containsKey(self, ch: str) -> bool:
Checks whether a child node exists for a character.
IMPORTANT:
ch is the character we want to check.
str means the input is a string.
bool means the method returns True or False.
LINE:
index = ord(ch) - ord('a')
Python's ord() returns the Unicode number of a character.
For lowercase English letters, subtracting ord('a')
gives us an index between 0 and 25.
Example:
ch = 'a'
ord('a') - ord('a') = 0
ch = 'b'
ord('b') - ord('a') = 1
ch = 'c'
ord('c') - ord('a') = 2
ch = 'z'
ord('z') - ord('a') = 25
Therefore:
'a' -> 0
'b' -> 1
'c' -> 2
'z' -> 25
LINE:
return self.links[index] is not None
Checks whether a child node exists at the calculated index.
If a node exists:
Returns True.
If the position contains None:
Returns False.
F. UNDERSTAND get()
--------------------------------------------------------
def get(self, ch: str):
Returns the child node associated with a character.
LINE:
index = ord(ch) - ord('a')
Converts the character into an index.
LINE:
return self.links[index]
Returns the child node stored at that position.
Example:
Suppose:
self.links[0] = TrieNode()
Calling:
get('a')
Returns the child node at index 0.
IMPORTANT:
get() does not create a node.
It only retrieves an existing node.
G. UNDERSTAND put()
--------------------------------------------------------
def put(self, ch: str, node) -> None:
Stores a child node at the position representing
the given character.
It receives two arguments:
ch:
The character we want to store.
node:
The child TrieNode object.
LINE:
index = ord(ch) - ord('a')
Converts the character into its array index.
LINE:
self.links[index] = node
Stores the child node at that position.
Example:
node.put('a', TrieNode())
The child node is stored at index 0.
IMPORTANT DIFFERENCE:
get() retrieves an existing node.
put() stores a node.
H. UNDERSTAND setEnd()
--------------------------------------------------------
def setEnd(self) -> None:
Marks the current node as the end of a complete word.
LINE:
self.is_end = True
Changes the boolean value to True.
Example:
After inserting "app":
The node representing the final 'p' becomes:
is_end = True
This allows search("app") to return True.
I. UNDERSTAND isEnd()
--------------------------------------------------------
def isEnd(self) -> bool:
Checks whether a complete word ends at the current node.
LINE:
return self.is_end
Returns the boolean value.
If:
self.is_end = True
Returns True.
Otherwise:
Returns False.
J. CREATE THE TRIE CLASS
--------------------------------------------------------
class Trie:
Creates the main Trie class.
This class manages the root node and all Trie operations.
K. INITIALIZE THE TRIE
--------------------------------------------------------
def __init__(self):
This constructor runs when we create a Trie object.
LINE:
self.root = TrieNode()
Creates the root node.
The root is the starting point for every operation.
IMPORTANT:
The root does not represent a character.
It is simply the entry point of the Trie.
Example:
trie = Trie()
The structure initially contains only the root node.
L. UNDERSTAND insert()
--------------------------------------------------------
def insert(self, word: str) -> None:
Inserts a word into the Trie.
word:
The string we want to insert.
None:
Means the method does not return a value.
STEP 1:
node = self.root
Starts from the root node.
Why?
Because every word must start from the root.
STEP 2:
for ch in word:
Visits every character in the word.
Example:
word = "apple"
The loop processes:
'a'
'p'
'p'
'l'
'e'
Each character is processed one at a time.
STEP 3:
if not node.containsKey(ch):
Checks whether the current node has a child
for the current character.
The not operator reverses the boolean result.
If containsKey() returns False:
not False = True
This means the child does not exist.
STEP 4:
node.put(ch, TrieNode())
Creates a new TrieNode and stores it
at the position representing the current character.
IMPORTANT:
We only create a new node when the required
child does not already exist.
Why?
Because different words can share prefixes.
Example:
Insert "apple".
Then insert "app".
The path:
a -> p -> p
already exists.
We reuse the existing nodes instead of creating
another copy.
STEP 5:
node = node.get(ch)
Moves to the child node representing the current character.
This is important because the next character
must be processed from the current node.
Example:
word = "cat"
First:
node moves to 'c'.
Second:
node moves to 'a'.
Third:
node moves to 't'.
STEP 6:
node.setEnd()
After processing all characters:
Mark the final node as the end of a complete word.
Example:
Insert "apple".
The node representing 'e' becomes:
is_end = True
IMPORTANT:
This does not mean every node on the path is
a complete word ending.
Only the final node is marked.
M. UNDERSTAND searchPrefix()
--------------------------------------------------------
def searchPrefix(self, word: str):
This helper method checks whether a complete path
exists for the supplied string.
It does not check whether the final node represents
the end of an inserted word.
STEP 1:
node = self.root
Start from the root.
STEP 2:
for ch in word:
Visit every character.
STEP 3:
if node.containsKey(ch):
Check whether the current character has a child node.
If the child exists:
Move to that child.
STEP 4:
node = node.get(ch)
Move forward through the Trie.
STEP 5:
else:
return None
If the required child does not exist:
The path cannot be completed.
Return None immediately.
STEP 6:
return node
If every character exists:
Return the final node.
IMPORTANT:
searchPrefix() only checks the path.
It does not check is_end.
That is why we can reuse it for both search()
and startsWith().
N. UNDERSTAND search()
--------------------------------------------------------
def search(self, word: str) -> bool:
Checks whether the complete word exists.
LINE:
node = self.searchPrefix(word)
Calls searchPrefix().
It returns either:
1. A TrieNode object.
2. None.
LINE:
return node is not None and node.isEnd()
This line has two conditions.
CONDITION 1:
node is not None
Checks whether the path exists.
CONDITION 2:
node.isEnd()
Checks whether a complete word ends at that node.
Both conditions must be True.
Example:
Insert:
"apple"
Search:
"app"
The path exists.
Therefore:
node is not None = True
But:
node.isEnd() = False
Final result:
True and False = False
Therefore:
search("app") returns False.
Now insert "app".
The final 'p' node is marked as an end.
Now:
node.isEnd() = True
Final result:
True and True = True
Therefore:
search("app") returns True.
O. UNDERSTAND startsWith()
--------------------------------------------------------
def startsWith(self, prefix: str) -> bool:
Checks whether a prefix exists in the Trie.
LINE:
node = self.searchPrefix(prefix)
Searches for the complete prefix path.
LINE:
return node is not None
If the path exists:
Returns True.
If the path does not exist:
Returns False.
IMPORTANT DIFFERENCE:
search():
Checks whether the final node is the end
of a complete inserted word.
startsWith():
Only checks whether the prefix path exists.
It does not require is_end to be True.
6. COMPLETE DRY RUN
--------------------------------------------------------
INPUT:
trie = Trie()
trie.insert("apple")
trie.search("apple")
trie.search("app")
trie.startsWith("app")
trie.insert("app")
trie.search("app")
INITIAL STATE:
root = TrieNode()
root.links = [None, None, ..., None]
root.is_end = False
OPERATION 1: INSERT "apple"
--------------------------------------------------------
trie.insert("apple")
STEP 1:
node = self.root
We start from the root.
STEP 2:
Process character 'a'.
Check:
node.containsKey('a')
The child does not exist.
Result:
False
Create a new node:
node.put('a', TrieNode())
Move to the new child:
node = node.get('a')
STEP 3:
Process character 'p'.
Check:
node.containsKey('p')
The child does not exist.
Create a new node:
node.put('p', TrieNode())
Move to the child:
node = node.get('p')
STEP 4:
Process the second 'p'.
The required child does not exist.
Create another node.
Move to the child.
STEP 5:
Process character 'l'.
The required child does not exist.
Create another node.
Move to the child.
STEP 6:
Process character 'e'.
The required child does not exist.
Create another node.
Move to the child.
STEP 7:
All characters have been processed.
Execute:
node.setEnd()
The final node representing 'e' becomes:
is_end = True
FINAL STRUCTURE:
root
 |
 a
 |
 p
 |
 p
 |
 l
 |
 e (END)
OPERATION 2: SEARCH "apple"
--------------------------------------------------------
trie.search("apple")
STEP 1:
node = self.searchPrefix("apple")
Start from the root.
STEP 2:
Search for 'a'.
The child exists.
Move to 'a'.
STEP 3:
Search for 'p'.
The child exists.
Move to 'p'.
STEP 4:
Search for the second 'p'.
The child exists.
Move to the second 'p'.
STEP 5:
Search for 'l'.
The child exists.
Move to 'l'.
STEP 6:
Search for 'e'.
The child exists.
Move to 'e'.
STEP 7:
searchPrefix() returns the final node.
Now execute:
return node is not None and node.isEnd()
First condition:
node is not None
True.
Second condition:
node.isEnd()
True.
FINAL RESULT:
True
OPERATION 3: SEARCH "app"
--------------------------------------------------------
trie.search("app")
STEP 1:
Search for 'a'.
The child exists.
STEP 2:
Search for the first 'p'.
The child exists.
STEP 3:
Search for the second 'p'.
The child exists.
STEP 4:
searchPrefix() returns the node representing
the second 'p'.
Now check:
node is not None
True.
Check:
node.isEnd()
False.
Why?
Because we inserted "apple", not "app".
The node representing the second 'p' has not
been marked as the end of a complete word.
FINAL RESULT:
True and False = False
Therefore:
search("app") returns False.
OPERATION 4: startsWith("app")
--------------------------------------------------------
trie.startsWith("app")
STEP 1:
Search for 'a'.
The child exists.
STEP 2:
Search for 'p'.
The child exists.
STEP 3:
Search for the second 'p'.
The child exists.
STEP 4:
searchPrefix() returns the final node.
Execute:
return node is not None
The node exists.
FINAL RESULT:
True
IMPORTANT:
We do not check isEnd() here.
That is why "app" can be a valid prefix
even though it is not yet a complete word.
OPERATION 5: INSERT "app"
--------------------------------------------------------
trie.insert("app")
STEP 1:
Start from the root.
node = self.root
STEP 2:
Process 'a'.
The child already exists.
We do not create another node.
Move to the existing 'a' node.
STEP 3:
Process the first 'p'.
The child already exists.
Move to the existing 'p' node.
STEP 4:
Process the second 'p'.
The child already exists.
Move to the existing second 'p' node.
STEP 5:
All characters have been processed.
Execute:
node.setEnd()
Now the node representing the second 'p' becomes:
is_end = True
IMPORTANT:
We reused the existing path.
We did not create another path for "app".
FINAL STRUCTURE:
root
 |
 a
 |
 p
 |
 p (END)
 |
 l
 |
 e (END)
The same node can be the end of one word
and also have children for longer words.
OPERATION 6: SEARCH "app"
--------------------------------------------------------
trie.search("app")
STEP 1:
Search for 'a'.
The child exists.
STEP 2:
Search for the first 'p'.
The child exists.
STEP 3:
Search for the second 'p'.
The child exists.
STEP 4:
The final node is returned.
Check:
node is not None
True.
Check:
node.isEnd()
True.
Because we inserted "app".
FINAL RESULT:
True
7. WHY DO WE USE A TRIE?
--------------------------------------------------------
A Trie is useful when we need to store and search
many strings that share common prefixes.
Example:
apple
app
application
apply
These words share the prefix:
app
The Trie can reuse the same nodes for shared characters.
Instead of storing the same prefix multiple times,
the Trie shares the existing path.
IMPORTANT APPLICATIONS:
1. Autocomplete
   Suggest words while a user types.
2. Spellchecker
   Check whether a word exists in a dictionary.
3. Prefix searching
   Find words beginning with a particular prefix.
4. Dictionary implementation
   Store and retrieve words efficiently.
8. TIME COMPLEXITY
--------------------------------------------------------
Let:
L = Length of the input word or prefix.
N = Number of inserted words.
A. INSERT()
Time complexity:
O(L)
Why?
The insert() method visits every character once.
For every character, it performs:
1. containsKey()
2. put(), if necessary.
3. get()
Each list access takes O(1) time.
Therefore:
Total time = O(L)
B. SEARCH()
Time complexity:
O(L)
Why?
search() calls searchPrefix().
searchPrefix() visits every character once.
After reaching the final node, isEnd() takes O(1).
Therefore:
Total time = O(L)
C. startsWith()
Time complexity:
O(L)
Why?
startsWith() calls searchPrefix().
It visits every character in the prefix once.
Therefore:
Total time = O(L)
IMPORTANT:
The time complexity depends on the length of the
input word or prefix.
It does not require checking every word stored
inside the Trie.
9. SPACE COMPLEXITY
--------------------------------------------------------
Let:
T = Total number of Trie nodes.
A. TRIE STORAGE
Each TrieNode contains:
1. A list of 26 child references.
2. One boolean variable.
Every node uses 26 child-reference positions.
If the Trie contains T nodes:
Total storage for child references is proportional
to 26 * T.
Because 26 is a constant:
Space complexity = O(T)
B. INSERTION SPACE
The insert() method creates new nodes when needed.
In the worst case, inserting a word of length L
can create L new nodes.
Additional space:
O(L)
C. SEARCH SPACE
The search() and startsWith() methods only use
a few variables and do not create new nodes.
Additional space:
O(1)
IMPORTANT:
The Trie itself requires O(T) storage.
The insert() operation can create up to O(L)
additional nodes.
10. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: SEARCH IN AN EMPTY TRIE
Input:
trie = Trie()
trie.search("apple")
Expected:
False
Reason:
No characters have been inserted.
The first required child does not exist.
EDGE CASE 2: INSERT AND SEARCH ONE CHARACTER
Input:
trie = Trie()
trie.insert("a")
trie.search("a")
Expected:
True
Reason:
The node representing 'a' is marked as the end
of a complete word.
EDGE CASE 3: SEARCH FOR A PREFIX THAT IS NOT A WORD
Input:
trie = Trie()
trie.insert("apple")
trie.search("app")
Expected:
False
Reason:
The path exists, but the final node is not
marked as a complete word.
EDGE CASE 4: CHECK A VALID PREFIX
Input:
trie = Trie()
trie.insert("apple")
trie.startsWith("app")
Expected:
True
Reason:
The path for "app" exists.
EDGE CASE 5: INSERT A PREFIX AFTER A LONGER WORD
Input:
trie = Trie()
trie.insert("apple")
trie.insert("app")
trie.search("app")
Expected:
True
Reason:
The existing node is reused and marked as
the end of a complete word.
EDGE CASE 6: INSERT A LONGER WORD AFTER A PREFIX
Input:
trie = Trie()
trie.insert("app")
trie.insert("apple")
trie.search("app")
Expected:
True
Reason:
The node representing "app" remains marked
as the end of a complete word.
Adding more characters does not remove that mark.
EDGE CASE 7: INSERT THE SAME WORD TWICE
Input:
trie = Trie()
trie.insert("apple")
trie.insert("apple")
trie.search("apple")
Expected:
True
Reason:
The existing nodes are reused.
The final node remains marked as the end.
EDGE CASE 8: SEARCH FOR A NONEXISTENT CHARACTER
Input:
trie = Trie()
trie.insert("apple")
trie.search("banana")
Expected:
False
Reason:
The required path does not exist.
EDGE CASE 9: EMPTY PREFIX
Input:
trie = Trie()
trie.insert("apple")
trie.startsWith("")
Expected:
True
Reason:
searchPrefix("") processes zero characters.
It immediately returns the root node.
The root exists.
Therefore, the empty prefix returns True.
EDGE CASE 10: EMPTY WORD
Input:
trie = Trie()
trie.insert("")
trie.search("")
Expected:
True
Reason:
insert("") processes zero characters.
It marks the root node as the end of a word.
Therefore, search("") returns True.
NOTE:
This solution assumes lowercase English letters
from 'a' to 'z'.
11. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Insert:
apple
Search:
apple
Expected:
True
Test 2:
Insert:
apple
Search:
app
Expected:
False
Test 3:
Insert:
apple
startsWith:
app
Expected:
True
Test 4:
Insert:
apple
app
Search:
app
Expected:
True
Test 5:
Insert:
app
apple
Search:
apple
Expected:
True
Test 6:
Insert:
apple
apple
Search:
apple
Expected:
True
Test 7:
Insert:
cat
Search:
car
Expected:
False
Test 8:
Insert:
hello
startsWith:
hel
Expected:
True
Test 9:
Insert:
apple
startsWith:
banana
Expected:
False
Test 10:
Empty Trie
Search:
apple
Expected:
False
Test 11:
Insert:
a
Search:
a
Expected:
True
Test 12:
Insert:
apple
Search:
""
Expected:
False
Test 13:
Insert:
apple
startsWith:
""
Expected:
True
Test 14:
Insert:
""
Search:
""
Expected:
True
========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand what a Trie is.
[ ] I understand why a Trie is called a Prefix Tree.
[ ] I understand how a Trie stores characters.
[ ] I understand what a TrieNode represents.
[ ] I understand why we use two classes.
[ ] I understand why we use a list of 26 positions.
[ ] I understand why we initialize links with None.
[ ] I understand what is_end stores.
[ ] I understand why the root does not represent a character.
[ ] I understand how ord() works.
[ ] I understand how ord(ch) - ord('a') calculates an index.
[ ] I understand the containsKey() method.
[ ] I understand the get() method.
[ ] I understand the put() method.
[ ] I understand the setEnd() method.
[ ] I understand the isEnd() method.
[ ] I understand how the Trie constructor works.
[ ] I understand why insertion starts from the root.
[ ] I understand how the insert() method works.
[ ] I understand why we create a node only when necessary.
[ ] I understand why shared prefixes reuse existing nodes.
[ ] I understand why we move to the child node.
[ ] I understand why we mark the final node using setEnd().
[ ] I understand how searchPrefix() works.
[ ] I understand why searchPrefix() returns None.
[ ] I understand why searchPrefix() does not check is_end.
[ ] I understand how search() works.
[ ] I understand why search() checks two conditions.
[ ] I understand the difference between search() and startsWith().
[ ] I understand why startsWith() does not check is_end.
[ ] I understand how inserting a shorter word works.
[ ] I understand how inserting a longer word works.
[ ] I understand how duplicate words are handled.
[ ] I understand how an empty prefix is handled.
[ ] I understand how an empty word is handled.
[ ] I understand why insertion takes O(L) time.
[ ] I understand why searching takes O(L) time.
[ ] I understand why prefix searching takes O(L) time.
[ ] I understand why Trie storage takes O(T) space.
[ ] I understand the edge cases.
[ ] I can write the Trie implementation without looking.
========================================================
"""
# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------
trie = Trie()
test_cases = [
    ("apple", "search", "apple", True),
    ("apple", "search", "app", False),
    ("apple", "startsWith", "app", True),
    ("app", "insert_search", "app", True),
    ("apple", "startsWith", "banana", False),
    ("hello", "startsWith", "hel", True),
    ("cat", "search", "car", False),
    ("a", "search", "a", True),
]
passed = 0
print("IMPLEMENT TRIE - TEST RESULTS")
print("----------------------------------------------")
for inserted_word, operation, query, expected in test_cases:
    test_trie = Trie()
    test_trie.insert(inserted_word)
    if operation == "search":
        result = test_trie.search(query)
    elif operation == "startsWith":
        result = test_trie.startsWith(query)
    elif operation == "insert_search":
        test_trie.insert(query)
        result = test_trie.search(query)
    print("Inserted word:", inserted_word)
    print("Operation:", operation)
    print("Query:", query)
    print("Expected:", expected)
    print("Actual:", result)
    if result == expected:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("----------------------------------------------")
# Additional test: empty Trie
empty_trie = Trie()
result = empty_trie.search("apple")
expected = False
print("Test: Search in an empty Trie")
print("Expected:", expected)
print("Actual:", result)
if result == expected:
    print("Status: PASS")
    passed += 1
else:
    print("Status: FAIL")
print("----------------------------------------------")
# Additional test: empty prefix
empty_prefix_trie = Trie()
empty_prefix_trie.insert("apple")
result = empty_prefix_trie.startsWith("")
expected = True
print("Test: Empty prefix")
print("Expected:", expected)
print("Actual:", result)
if result == expected:
    print("Status: PASS")
    passed += 1
else:
    print("Status: FAIL")
print("----------------------------------------------")
# Additional test: empty word
empty_word_trie = Trie()
empty_word_trie.insert("")
result = empty_word_trie.search("")
expected = True
print("Test: Empty word")
print("Expected:", expected)
print("Actual:", result)
if result == expected:
    print("Status: PASS")
    passed += 1
else:
    print("Status: FAIL")
print("----------------------------------------------")
print("FINAL RESULT:", passed, "/", len(test_cases) + 3, "TESTS PASSED")