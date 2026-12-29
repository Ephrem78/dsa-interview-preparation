
"""
========================================================
PROBLEM: DESIGN ADD AND SEARCH WORDS DATA STRUCTURE
TOPIC: TRIE
APPROACH: TRIE + DEPTH-FIRST SEARCH (DFS) + BACKTRACKING
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Design a data structure that supports two main operations:
1. addWord(word)
   Adds a new word to the data structure.
2. search(word)
   Checks whether a word exists in the data structure.
IMPORTANT:
The search function supports a special character:
'.'
The dot represents ANY SINGLE LETTER.
Example:
search("bad")
Checks whether the exact word "bad" exists.
search(".ad")
The first character can be any letter.
Possible matches include:
"bad", "dad", "mad".
search("b..")
The first character must be "b".
The second and third characters can be any letters.
IMPORTANT:
Each dot represents exactly ONE character.
The search must match a complete word.
Finding a matching prefix is not enough.
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Operations:
addWord("bad")
addWord("dad")
addWord("mad")
search("pad")
search("bad")
search(".ad")
search("b..")
Output:
False
True
True
True
Explanation:
1. search("pad")
   "pad" does not exist.
   Result = False
2. search("bad")
   "bad" exists.
   Result = True
3. search(".ad")
   "." can represent any letter.
   "bad", "dad", and "mad" all match.
   Result = True
4. search("b..")
   "b" must match the first character.
   The remaining two characters can be anything.
   "bad" matches.
   Result = True
Example 2:
addWord("apple")
search("apple")
Output: True
search("app")
Output: False
search("a....")
Output: True
Explanation:
"app" is only a prefix of "apple".
It is not a complete word.
"a...." contains five characters.
It can match "apple".
3. MY APPROACH: TRIE + DFS + BACKTRACKING
--------------------------------------------------------
I use two main concepts:
1. TRIE
2. DEPTH-FIRST SEARCH (DFS)
WHAT IS A TRIE?
A Trie is a tree-like data structure used to store words.
Each node represents a character position in a word.
Each node contains:
1. A dictionary of children.
2. A boolean variable called is_end.
The children dictionary stores:
Character -> Child TrieNode
Example:
Words:
"bad"
"dad"
"mad"
The Trie shares the common structure where possible.
Each complete word ends at a node where:
is_end = True
WHY DO WE USE A TRIE?
A Trie allows us to:
1. Add words character by character.
2. Search words character by character.
3. Explore multiple possible paths when we find a dot.
WHY DO WE NEED DFS?
Normally, searching a Trie follows one path.
Example:
search("bad")
We follow:
b -> a -> d
But what happens when we search:
".ad"
The first character is a dot.
It can represent:
b, d, m, or any other available character.
We must explore every possible child at that position.
DFS allows us to explore these different paths.
WHY DO WE NEED BACKTRACKING?
When we find a dot, we explore one child at a time.
If one path does not produce a complete matching word, we return and try another child.
This is backtracking.
MY STEPS:
A. INITIALIZATION
1. Create a TrieNode class.
2. Create an empty dictionary for children.
3. Create a boolean variable is_end.
4. Initialize the WordDictionary with a root node.
B. ADD WORD
1. Start from the root node.
2. Visit every character in the word.
3. Check whether the character exists in the current node's children.
4. If it does not exist, create a new TrieNode.
5. Move to the child node.
6. Continue until all characters are processed.
7. Mark the final node as a complete word.
C. SEARCH WORD
1. Start searching from the root node.
2. Examine the current character.
3. If the character is a normal letter:
   a. Check whether the letter exists.
   b. If it does not exist, return False.
   c. Otherwise, move to its child node.
4. If the character is a dot:
   a. Explore every child node.
   b. Recursively search the remaining characters.
   c. If any path produces a complete matching word,
      return True.
   d. If no path matches, return False.
5. After processing all characters:
   Check whether the final node marks a complete word.
6. Return the result.
4. PYTHON SOLUTION
--------------------------------------------------------
"""
class TrieNode:
    def __init__(self):
        # Store child nodes using their characters as keys
        self.children = {}
        # Mark whether a complete word ends at this node
        self.is_end = False
class WordDictionary:
    def __init__(self):
        # Create the root node of the Trie
        self.trie = TrieNode()
    def addWord(self, word: str) -> None:
        # Start from the root node
        node = self.trie
        # Visit every character in the word
        for ch in word:
            # Create a child node if the character does not exist
            if ch not in node.children:
                node.children[ch] = TrieNode()
            # Move to the child node
            node = node.children[ch]
        # Mark the final node as the end of a complete word
        node.is_end = True
    def searchInNode(self, word: str, node: TrieNode) -> bool:
        # Visit every character in the remaining search word
        for i, ch in enumerate(word):
            # Handle the wildcard character
            if ch == '.':
                # Explore every possible child node
                for child in node.children.values():
                    # Recursively search the remaining characters
                    if self.searchInNode(word[i + 1:], child):
                        return True
                # No child produced a complete matching word
                return False
            # Handle a normal character
            if ch not in node.children:
                return False
            # Move to the matching child node
            node = node.children[ch]
        # Check whether the final node marks a complete word
        return node.is_end
    def search(self, word: str) -> bool:
        # Start searching from the root node
        return self.searchInNode(word, self.trie)
"""
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
A. CREATE THE TRIENODE CLASS
--------------------------------------------------------
class TrieNode:
Creates a class called TrieNode.
Each object of this class represents one node in the Trie.
def __init__(self):
This is the constructor.
It runs automatically when we create a new TrieNode.
Example:
node = TrieNode()
Python automatically calls __init__().
B. CREATE THE CHILDREN DICTIONARY
--------------------------------------------------------
self.children = {}
Creates an empty Python dictionary.
This dictionary stores the child nodes.
The structure is:
Character -> TrieNode
Example:
self.children = {
    "b": TrieNode(),
    "d": TrieNode(),
    "m": TrieNode()
}
This means the current node has three children.
One for:
"b"
"d"
"m"
IMPORTANT:
The dictionary keys are characters.
The dictionary values are TrieNode objects.
WHY DO WE USE A DICTIONARY?
Because we need to:
1. Check whether a character exists.
2. Access its corresponding child node.
3. Explore all available child nodes.
Dictionary lookup takes O(1) average time.
C. MARK THE END OF A WORD
--------------------------------------------------------
self.is_end = False
Creates a boolean variable.
It tells us whether a complete word ends at this node.
There are two possible values:
True:
A complete word ends here.
False:
A complete word does not end here.
Example:
Suppose we add:
"apple"
The Trie contains:
a -> p -> p -> l -> e
The final node representing "e" has:
is_end = True
The node representing the second "p" has:
is_end = False
WHY IS THIS IMPORTANT?
Consider:
addWord("apple")
search("app")
The Trie contains the path:
a -> p -> p
But "app" is not a complete word.
Therefore:
search("app") = False
The is_end variable helps us distinguish a complete word from a prefix.
D. INITIALIZE THE WORDDICTIONARY
--------------------------------------------------------
class WordDictionary:
Creates the main class.
This class provides:
1. addWord()
2. search()
3. searchInNode()
def __init__(self):
Initializes the WordDictionary object.
self.trie = TrieNode()
Creates the root node.
The root is the starting point of the Trie.
IMPORTANT:
The root does not represent a letter.
It is simply the starting node.
Example:
wordDictionary = WordDictionary()
The structure initially looks like:
root
 |
 {}
There are no words yet.
E. ADD A WORD
--------------------------------------------------------
def addWord(self, word: str) -> None:
Creates a function called addWord.
Parameters:
self:
The current WordDictionary object.
word:
The word we want to insert.
str:
Means word is a string.
-> None:
Means the function does not return a value.
F. START FROM THE ROOT NODE
--------------------------------------------------------
node = self.trie
Creates a variable called node.
It points to the root node.
WHY?
Every new word must start from the root.
Example:
addWord("bad")
Initially:
node = root
G. VISIT EVERY CHARACTER
--------------------------------------------------------
for ch in word:
Loops through every character in the word.
Example:
word = "bad"
The loop processes:
Iteration 1:
ch = "b"
Iteration 2:
ch = "a"
Iteration 3:
ch = "d"
Each character is processed separately.
H. CHECK WHETHER THE CHARACTER EXISTS
--------------------------------------------------------
if ch not in node.children:
Checks whether the current character exists in the current node's children dictionary.
Example:
node.children = {}
ch = "b"
Check:
"b" not in node.children
Result:
True
This means we do not have a child representing "b".
I. CREATE A NEW CHILD NODE
--------------------------------------------------------
node.children[ch] = TrieNode()
Creates a new TrieNode and stores it in the dictionary.
Example:
ch = "b"
After:
node.children[ch] = TrieNode()
The dictionary becomes:
node.children = {
    "b": TrieNode()
}
IMPORTANT:
The character is the dictionary key.
The newly created TrieNode is the dictionary value.
WHY DO WE CREATE A NODE?
Because the current word contains a character that does not exist in this Trie path.
We need to create a node to represent it.
J. MOVE TO THE CHILD NODE
--------------------------------------------------------
node = node.children[ch]
Moves the current node to the child representing the current character.
Example:
node.children = {
    "b": TrieNode()
}
ch = "b"
After:
node = node.children["b"]
We are now inside the node representing "b".
IMPORTANT:
This line does not create a new node.
It simply moves our reference to an existing child node.
WHY DO WE NEED THIS?
Because the next character must be inserted under the current character.
For "bad":
First:
root -> b
Second:
b -> a
Third:
a -> d
K. MARK THE END OF THE WORD
--------------------------------------------------------
node.is_end = True
After processing every character, we reach the final node.
We mark that node as the end of a complete word.
Example:
addWord("bad")
Trie path:
root -> b -> a -> d
At the final node:
is_end = True
IMPORTANT:
We mark the final node, not every node.
WHY?
Because we need to distinguish complete words from prefixes.
Example:
addWord("bad")
search("ba")
Returns False.
search("bad")
Returns True.
L. SEARCH IN A TRIE NODE
--------------------------------------------------------
def searchInNode(self, word: str, node: TrieNode) -> bool:
This function performs the actual searching.
It receives two parameters:
word:
The remaining characters we need to search.
node:
The Trie node where searching should begin.
-> bool:
Means the function returns True or False.
WHY DO WE NEED THIS FUNCTION?
Because wildcard searching may require exploring several different Trie paths.
We use recursion to search each possible path.
M. VISIT EVERY CHARACTER
--------------------------------------------------------
for i, ch in enumerate(word):
enumerate() gives us two things:
1. The index of the character.
2. The character itself.
Example:
word = "bad"
enumerate(word) produces:
(0, "b")
(1, "a")
(2, "d")
Therefore:
Iteration 1:
i = 0
ch = "b"
Iteration 2:
i = 1
ch = "a"
Iteration 3:
i = 2
ch = "d"
WHY DO WE NEED THE INDEX?
Because when we find a dot, we need to search the remaining part of the word.
The index tells us where the remaining characters begin.
N. CHECK FOR THE WILDCARD
--------------------------------------------------------
if ch == '.':
Checks whether the current character is a dot.
A dot can match any single character.
Example:
search(".ad")
The first character is:
ch = "."
Therefore, we enter the wildcard condition.
O. EXPLORE EVERY CHILD NODE
--------------------------------------------------------
for child in node.children.values():
This loop visits every child node of the current Trie node.
Remember:
node.children is a dictionary.
Example:
node.children = {
    "b": TrieNode(),
    "d": TrieNode(),
    "m": TrieNode()
}
node.children.values()
Returns the child nodes.
The loop explores:
1. The child representing "b".
2. The child representing "d".
3. The child representing "m".
WHY DO WE EXPLORE EVERY CHILD?
Because the dot can match any available character.
For:
search(".ad")
We need to check:
bad
dad
mad
We cannot choose only one character.
We must explore all possible children.
P. RECURSIVELY SEARCH THE REMAINING CHARACTERS
--------------------------------------------------------
if self.searchInNode(word[i + 1:], child):
THIS IS THE MOST IMPORTANT LINE IN THE WILDCARD SEARCH.
Let's understand it.
PART 1:
word[i + 1:]
This is Python slicing.
It returns the remaining part of the word after the current character.
Example:
word = ".ad"
i = 0
word[i + 1:]
word[1:]
Result:
"ad"
We remove the dot because we have already matched it using the current child.
PART 2:
child
This is the child node we are currently exploring.
For example:
We might choose:
b
Now the recursive function starts from the node representing "b".
PART 3:
self.searchInNode(...)
Calls the same function again.
This is called recursion.
Example:
Original search:
searchInNode(".ad", root)
After choosing the "b" child:
searchInNode("ad", b_node)
The recursive call searches the remaining characters.
WHY DO WE USE RECURSION?
Because every dot can create multiple possible paths.
We need to search each path independently.
Q. RETURN TRUE WHEN A PATH MATCHES
--------------------------------------------------------
return True
If one recursive search returns True, we immediately return True.
Example:
Trie contains:
"bad"
"dad"
"mad"
Search:
".ad"
We explore:
1. b -> a -> d
   Result = True
We do not need to explore the remaining children.
The entire search can return True immediately.
IMPORTANT:
We only need ONE successful path.
R. RETURN FALSE WHEN NO CHILD MATCHES
--------------------------------------------------------
return False
This line executes after all possible children have been explored.
If none of them produces a complete matching word, we return False.
Example:
Trie contains:
"bad"
"dad"
Search:
".az"
We explore:
b -> a -> z
Result = False
d -> a -> z
Result = False
No path matches.
Therefore:
search(".az") = False
IMPORTANT:
The return False is outside the for loop.
This means we only return False after trying every child.
S. CHECK NORMAL CHARACTERS
--------------------------------------------------------
if ch not in node.children:
This handles normal letters.
Example:
search("bad")
When:
ch = "b"
We check whether "b" exists in the current node's children.
If it does not exist:
return False
There is no possible matching path.
T. MOVE TO THE MATCHING CHILD
--------------------------------------------------------
node = node.children[ch]
If the character exists, move to its child node.
Example:
Current character:
ch = "b"
Move to:
node.children["b"]
Then continue searching the next character.
IMPORTANT:
For normal characters, we follow exactly one path.
For dots, we explore multiple paths.
U. CHECK WHETHER A COMPLETE WORD EXISTS
--------------------------------------------------------
return node.is_end
This line executes after every character has been processed.
It checks whether the current node represents the end of a complete word.
Example 1:
Trie contains:
"apple"
Search:
"app"
The search reaches the node representing the second "p".
But:
node.is_end = False
Therefore:
search("app") = False
Example 2:
Search:
"apple"
The search reaches the final "e" node.
There:
node.is_end = True
Therefore:
search("apple") = True
IMPORTANT:
We must check is_end.
Reaching the end of the search string does not automatically mean that a complete word exists.
V. CREATE THE SEARCH FUNCTION
--------------------------------------------------------
def search(self, word: str) -> bool:
This is the public search function.
It receives the word we want to find.
return self.searchInNode(word, self.trie)
Starts searching from:
1. The complete search word.
2. The root node.
The recursive search function handles the rest.
WHY SEPARATE THESE FUNCTIONS?
search():
Provides a simple public interface.
searchInNode():
Handles the actual Trie traversal and wildcard searching.
6. COMPLETE DRY RUN
--------------------------------------------------------
Input:
wordDictionary = WordDictionary()
wordDictionary.addWord("bad")
wordDictionary.addWord("dad")
wordDictionary.addWord("mad")
wordDictionary.search(".ad")
INITIAL TRIE:
The root has three children:
b
d
m
Each child has:
a
Each "a" node has:
d
Each final "d" node has:
is_end = True
VISUAL STRUCTURE:
             ROOT
          /    |    \
         b     d     m
         |     |     |
         a     a     a
         |     |     |
         d     d     d
         T     T     T
T = is_end is True
SEARCH:
".ad"
INITIAL STATE:
word = ".ad"
node = root
ITERATION 1:
i = 0
ch = "."
Check:
ch == '.'
TRUE.
We found a wildcard.
We need to explore every child of the root.
AVAILABLE CHILDREN:
b
d
m
FIRST PATH: CHOOSE "b"
Call:
searchInNode("ad", b_node)
Now:
word = "ad"
node = b_node
ITERATION 1:
i = 0
ch = "a"
Check:
"a" in node.children
TRUE.
Move to the "a" node.
node = node.children["a"]
ITERATION 2:
i = 1
ch = "d"
Check:
"d" in node.children
TRUE.
Move to the "d" node.
node = node.children["d"]
All characters have been processed.
Check:
node.is_end
Result:
True
The word "bad" exists.
The recursive call returns:
True
The original wildcard search receives True.
Therefore:
search(".ad") = True
IMPORTANT:
We stop immediately.
We do not need to explore "dad" or "mad".
SECOND DRY RUN: SEARCH A WORD THAT DOES NOT EXIST
Input:
wordDictionary.search("pad")
INITIAL STATE:
word = "pad"
node = root
ITERATION 1:
i = 0
ch = "p"
Check:
"p" in node.children
Result:
False
The root does not contain a child representing "p".
Therefore:
return False
FINAL RESULT:
search("pad") = False
THIRD DRY RUN: SEARCH A PREFIX
Input:
wordDictionary.search("ba")
ITERATION 1:
ch = "b"
The character exists.
Move to the "b" node.
ITERATION 2:
ch = "a"
The character exists.
Move to the "a" node.
All search characters have been processed.
Now check:
node.is_end
Result:
False
Why?
Because "ba" is only a prefix of "bad".
It is not a complete word.
FINAL RESULT:
search("ba") = False
FOURTH DRY RUN: MULTIPLE WILDCARDS
Input:
wordDictionary.search("b..")
ITERATION 1:
i = 0
ch = "b"
This is a normal character.
The root contains "b".
Move to the "b" node.
ITERATION 2:
i = 1
ch = "."
This is a wildcard.
Available children:
a
Explore the "a" child.
Recursive call:
searchInNode(".", a_node)
ITERATION 3:
i = 0
ch = "."
This is another wildcard.
Available children:
d
Explore the "d" child.
Recursive call:
searchInNode("", d_node)
The remaining search string is empty.
Check:
node.is_end
Result:
True
The complete word "bad" exists.
FINAL RESULT:
search("b..") = True
7. WHY THIS IS DFS AND BACKTRACKING
--------------------------------------------------------
DFS means:
DEPTH-FIRST SEARCH.
It explores one path as far as possible before trying another path.
In this problem, normal characters follow one path.
A dot creates multiple possible paths.
Example:
Trie contains:
bad
dad
mad
Search:
.ad
The first dot creates three possible paths:
Path 1:
b -> a -> d
Path 2:
d -> a -> d
Path 3:
m -> a -> d
The algorithm explores one path at a time.
If a path fails, it returns to the previous node and tries another child.
This is BACKTRACKING.
IMPORTANT:
We do not manually restore the node variable.
Each recursive call receives its own node reference.
When a recursive call finishes, the previous function call continues with its own local variables.
WHY IS THIS USEFUL?
We can explore different possible Trie paths without modifying or rebuilding the Trie.
8. TIME COMPLEXITY
--------------------------------------------------------
Let:
N = Number of characters in the word being inserted.
L = Number of characters in the search word.
B = Maximum number of possible children per Trie node.
For lowercase English letters:
B = 26
A. ADD WORD TIME COMPLEXITY
--------------------------------------------------------
for ch in word:
We visit every character exactly once.
For each character:
1. Check whether the child exists.
2. Create a node if necessary.
3. Move to the child.
Dictionary lookup and insertion take O(1) average time.
If the word contains N characters:
Total operations = N
Therefore:
ADD WORD = O(N)
B. SEARCH TIME COMPLEXITY
--------------------------------------------------------
NORMAL CHARACTER:
For a normal character, we follow one Trie path.
Each character requires an average O(1) dictionary lookup.
If there are no dots:
SEARCH = O(L)
WILDCARD CHARACTER:
For a dot, we may need to explore multiple children.
In the worst case, every position contains a dot.
For an alphabet of size B:
The maximum number of possible paths can grow exponentially.
Therefore, the worst-case time complexity is:
SEARCH = O(B^L)
For lowercase English letters:
SEARCH = O(26^L)
IMPORTANT:
This is a worst-case upper bound.
Actual search performance depends on:
1. The number of stored words.
2. The Trie structure.
3. The number of dots.
4. How early a matching path is found.
C. ADD WORD VS SEARCH
addWord():
O(N)
search() without dots:
O(L)
search() with dots:
O(26^L) worst case for a lowercase English alphabet.
9. SPACE COMPLEXITY
--------------------------------------------------------
A. TRIE STORAGE
--------------------------------------------------------
The Trie stores nodes representing characters.
If we insert W total characters across all words:
The maximum number of Trie nodes is:
O(W)
Shared prefixes reduce the number of nodes required.
Therefore:
TRIE SPACE = O(W)
B. RECURSION STACK
--------------------------------------------------------
The search function uses recursion when it encounters dots.
The maximum recursion depth is proportional to the search word length.
Therefore:
RECURSION SPACE = O(L)
C. SUBSTRING CREATION
--------------------------------------------------------
word[i + 1:]
Creates a new string containing the remaining characters.
Across recursive calls, these substrings can use additional memory.
A conservative worst-case bound for recursive substring storage is:
O(L^2)
D. TOTAL SPACE
Trie storage:
O(W)
Recursion and substring storage:
O(L^2)
Therefore:
TOTAL SPACE = O(W + L^2)
For a search that contains no dots, the additional search space is O(L^2) in this implementation because of the recursive substring approach.
IMPORTANT:
The Trie storage is persistent.
The recursion and substring memory are temporary during searching.
10. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: EXACT WORD EXISTS
Operations:
addWord("bad")
search("bad")
Expected:
True
Reason:
Every character exists and the final node has is_end = True.
EDGE CASE 2: WORD DOES NOT EXIST
Operations:
addWord("bad")
search("pad")
Expected:
False
Reason:
The root does not contain a "p" child.
EDGE CASE 3: ONE WILDCARD
Operations:
addWord("bad")
search(".ad")
Expected:
True
Reason:
The dot matches "b".
EDGE CASE 4: MULTIPLE WILDCARDS
Operations:
addWord("bad")
search("b..")
Expected:
True
Reason:
The two dots match "a" and "d".
EDGE CASE 5: ONLY WILDCARDS
Operations:
addWord("cat")
search("...")
Expected:
True
Reason:
Every character can match any letter.
EDGE CASE 6: PREFIX IS NOT A COMPLETE WORD
Operations:
addWord("apple")
search("app")
Expected:
False
Reason:
The final node of "app" has is_end = False.
EDGE CASE 7: WORD IS A PREFIX OF ANOTHER WORD
Operations:
addWord("app")
addWord("apple")
search("app")
Expected:
True
Reason:
The node representing the final "p" is marked as a complete word.
EDGE CASE 8: DIFFERENT WORD LENGTH
Operations:
addWord("bad")
search("....")
Expected:
False
Reason:
The search requires four characters, but the stored word has only three.
EDGE CASE 9: DUPLICATE WORD
Operations:
addWord("bad")
addWord("bad")
search("bad")
Expected:
True
Reason:
Adding an existing word does not create a different word.
EDGE CASE 10: EMPTY SEARCH STRING
Operations:
addWord("")
search("")
Expected:
False
Reason:
The root node is not marked as the end of a word.
EDGE CASE 11: MULTIPLE WORDS WITH THE SAME PREFIX
Operations:
addWord("bad")
addWord("bag")
addWord("bat")
search("ba.")
Expected:
True
Reason:
The dot can match:
d, g, or t.
EDGE CASE 12: WILDCARD WITH NO POSSIBLE MATCH
Operations:
addWord("bad")
search(".az")
Expected:
False
Reason:
No available path matches all three characters.
11. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Words:
["bad", "dad", "mad"]
Search:
"pad"
Expected:
False
Test 2:
Words:
["bad", "dad", "mad"]
Search:
"bad"
Expected:
True
Test 3:
Words:
["bad", "dad", "mad"]
Search:
".ad"
Expected:
True
Test 4:
Words:
["bad", "dad", "mad"]
Search:
"b.."
Expected:
True
Test 5:
Words:
["apple"]
Search:
"app"
Expected:
False
Test 6:
Words:
["apple"]
Search:
"a...."
Expected:
True
Test 7:
Words:
["cat"]
Search:
"..."
Expected:
True
Test 8:
Words:
["bad"]
Search:
"...."
Expected:
False
Test 9:
Words:
["app", "apple"]
Search:
"app"
Expected:
True
Test 10:
Words:
["bad", "bag", "bat"]
Search:
"ba."
Expected:
True
Test 11:
Words:
["bad"]
Search:
".az"
Expected:
False
Test 12:
Words:
["bad"]
Search:
""
Expected:
False
Test 13:
Words:
["bad"]
Search:
"b"
Expected:
False
Test 14:
Words:
["hello", "world"]
Search:
"h...."
Expected:
True
Test 15:
Words:
["hello", "world"]
Search:
"w.r.d"
Expected:
True
========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand the Add and Search Words problem.
[ ] I understand what a Trie is.
[ ] I understand why we use a Trie.
[ ] I understand what a TrieNode represents.
[ ] I understand why we use a dictionary for children.
[ ] I understand what self.children stores.
[ ] I understand the difference between dictionary keys and values.
[ ] I understand what is_end represents.
[ ] I understand why the root node does not represent a character.
[ ] I understand how the WordDictionary class works.
[ ] I understand how __init__() initializes the Trie.
[ ] I understand why addWord() starts from the root.
[ ] I understand how for ch in word works.
[ ] I understand how to check whether a child exists.
[ ] I understand how to create a new TrieNode.
[ ] I understand how node.children[ch] works.
[ ] I understand why we move to the child node.
[ ] I understand why we mark only the final node.
[ ] I understand how is_end distinguishes words from prefixes.
[ ] I understand how searchInNode() works.
[ ] I understand how enumerate() returns an index and character.
[ ] I understand what the dot wildcard represents.
[ ] I understand why a dot can match multiple characters.
[ ] I understand why we use node.children.values().
[ ] I understand how recursive calls work.
[ ] I understand what word[i + 1:] does.
[ ] I understand why we remove the already-matched character.
[ ] I understand why we pass child into the recursive function.
[ ] I understand why one successful path returns True.
[ ] I understand why we return False after trying all children.
[ ] I understand how normal characters follow one path.
[ ] I understand how wildcard characters explore multiple paths.
[ ] I understand what DFS means.
[ ] I understand what backtracking means.
[ ] I understand why the final return checks node.is_end.
[ ] I understand why a prefix is not necessarily a complete word.
[ ] I understand why addWord() takes O(N).
[ ] I understand why wildcard searching can take O(26^L).
[ ] I understand Trie storage complexity.
[ ] I understand recursion and substring space complexity.
[ ] I can write the TrieNode class without looking.
[ ] I can write the WordDictionary class without looking.
[ ] I can implement addWord() without looking.
[ ] I can implement wildcard search without looking.
========================================================
"""
# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------
wordDictionary = WordDictionary()
test_cases = [
    (["bad", "dad", "mad"], "pad", False),
    (["bad", "dad", "mad"], "bad", True),
    (["bad", "dad", "mad"], ".ad", True),
    (["bad", "dad", "mad"], "b..", True),
    (["apple"], "app", False),
    (["apple"], "a....", True),
    (["cat"], "...", True),
    (["bad"], "....", False),
    (["app", "apple"], "app", True),
    (["bad", "bag", "bat"], "ba.", True),
    (["bad"], ".az", False),
    (["bad"], "", False),
    (["bad"], "b", False),
    (["hello", "world"], "h....", True),
    (["hello", "world"], "w.r.d", True)
]
passed = 0
print("DESIGN ADD AND SEARCH WORDS - TEST RESULTS")
print("----------------------------------------------")
for words, search_word, expected in test_cases:
    wordDictionary = WordDictionary()
    for word in words:
        wordDictionary.addWord(word)
    result = wordDictionary.search(search_word)
    print("Words:", words)
    print("Search:", repr(search_word))
    print("Expected:", expected)
    print("Actual:", result)
    if result == expected:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("----------------------------------------------")
print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")
