"""
========================================================
PROBLEM: WORD SEARCH II
TOPIC: TRIE + BACKTRACKING + DEPTH-FIRST SEARCH (DFS)
APPROACH: TRIE + DFS + BACKTRACKING + TRIE PRUNING
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given:
1. A 2D board containing characters.
2. A list of strings called words.
Return all words that can be found on the board.
A word must be constructed using sequentially adjacent cells.
Adjacent cells can be:
1. Up
2. Down
3. Left
4. Right
IMPORTANT RULES:
1. We can move only horizontally or vertically.
2. We cannot move diagonally.
3. We cannot use the same cell more than once when constructing one word.
4. Every word must be constructed using neighboring cells in the correct order.
In simple words:
We need to find all the words from the given list that exist inside the character board.
IMPORTANT:
We use a Trie to store all the words.
We use DFS to explore possible paths on the board.
We use backtracking to restore the board after exploring each path.
We also use Trie pruning to remove branches that cannot produce any additional words.
========================================================
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
board = [
    ["o", "a", "a", "n"],
    ["e", "t", "a", "e"],
    ["i", "h", "k", "r"],
    ["i", "f", "l", "v"]
]
words = ["oath", "pea", "eat", "rain"]
Output:
["oath", "eat"]
Explanation:
WORD 1: "oath"
We can construct "oath" using:
o -> a -> t -> h
The cells are connected horizontally or vertically.
Therefore, "oath" exists.
WORD 2: "pea"
There is no valid path that constructs "pea".
Therefore, "pea" does not exist.
WORD 3: "eat"
We can construct "eat" using:
e -> a -> t
Therefore, "eat" exists.
WORD 4: "rain"
There is no valid path that constructs "rain".
Therefore, "rain" does not exist.
Final result:
["oath", "eat"]
--------------------------------------------------------
Example 2:
Input:
board = [
    ["a", "b"],
    ["c", "d"]
]
words = ["abcb"]
Output:
[]
Explanation:
We can move from:
a -> b -> c
However, constructing "abcb" would require using the same b cell again.
We cannot reuse the same cell within one word.
Therefore, the word does not exist.
--------------------------------------------------------
Example 3:
Input:
board = [
    ["a", "b"],
    ["a", "a"]
]
words = ["aba", "baa", "aaa"]
Output:
["aba", "baa"]
Explanation:
"aba" exists.
"baa" exists.
"aaa" cannot be constructed because there is no valid path using three distinct cells with the required neighboring relationships and letters.
========================================================
3. MY APPROACH: TRIE + DFS + BACKTRACKING
--------------------------------------------------------
I use four important concepts:
1. TRIE
2. DFS
3. BACKTRACKING
4. TRIE PRUNING
--------------------------------------------------------
A. WHAT IS A TRIE?
--------------------------------------------------------
A Trie is a tree-like data structure used to store and search strings.
Each node represents a character.
Characters are connected through child nodes.
Example:
words = ["cat", "car", "dog"]
The Trie looks like:
                 ROOT
                /    \
               c      d
               |      |
               a      o
              / \     |
             t   r    g
             *   *    *
The * represents the end of a complete word.
Notice:
"cat" and "car" share the prefix "ca".
Therefore, they share the same Trie nodes.
WHY DO WE USE A TRIE?
Imagine we search every word separately.
For every word, we would perform DFS on the board.
This repeats many searches for words with common prefixes.
Example:
words = ["apple", "application", "apply"]
All three words start with:
"appl"
A Trie stores this shared prefix only once.
During DFS, we can check whether the current character path exists in the Trie.
If it does not exist, we immediately stop exploring that path.
This avoids searching paths that cannot produce any word.
--------------------------------------------------------
B. WHAT IS DFS?
--------------------------------------------------------
DFS means Depth-First Search.
It explores one path as deeply as possible before trying another path.
Example:
board = [
    ["a", "b"],
    ["c", "d"]
]
Starting from "a":
We can explore:
a -> b -> d
Or:
a -> c -> d
DFS explores one possible path before returning to explore another.
--------------------------------------------------------
C. WHAT IS BACKTRACKING?
--------------------------------------------------------
Backtracking means:
1. Make a choice.
2. Explore the choice.
3. Undo the choice.
4. Try another choice.
In this problem, we temporarily mark a board cell as visited.
Example:
board[r][c] = "#"
This prevents DFS from using the same cell again during the current word search.
After exploring its neighboring cells, we restore the original character.
Example:
board[r][c] = char
WHY DO WE RESTORE THE CHARACTER?
Because another DFS path might need that cell.
The visited restriction applies only to the current path, not to the entire algorithm.
--------------------------------------------------------
D. WHAT IS TRIE PRUNING?
--------------------------------------------------------
Trie pruning means removing Trie branches that cannot produce any additional words.
Example:
Suppose our Trie contains:
words = ["cat", "car"]
After finding both words, the Trie branch starting with "c" might no longer be useful.
If a Trie node has:
node.word = None
and:
node.children = {}
It means:
1. There is no complete word ending at this node.
2. There are no additional words below this node.
Therefore, we can safely remove it from its parent.
WHY IS THIS USEFUL?
It prevents DFS from repeatedly exploring Trie branches that have already been completely used.
IMPORTANT:
We must remove the child from its actual parent.
We cannot always remove it from the root because the child might be several levels deep.
--------------------------------------------------------
MY STEPS:
--------------------------------------------------------
1. Create a TrieNode class.
2. Create the root Trie node.
3. Insert every word into the Trie.
4. Store the complete word in its final Trie node.
5. Find the number of board rows and columns.
6. Create an empty result list.
7. Define a DFS function.
8. For each starting cell:
   a. Get the current character.
   b. Check whether the character exists in the current Trie node.
   c. If it does not exist, stop this path.
   d. Move to the matching Trie child.
   e. Check whether a complete word ends here.
   f. If a word exists, add it to the result.
   g. Set node.word = None to avoid duplicates.
   h. Mark the current board cell as visited.
   i. Explore all four neighboring directions.
   j. Restore the original board character.
9. If the current Trie node has no remaining children and no complete word, remove it from its parent.
10. Start DFS from every board cell.
11. Return the result list.
========================================================
4. PYTHON SOLUTION
--------------------------------------------------------
"""
class TrieNode:
    def __init__(self):
        # Store character-to-child node connections
        self.children = {}
        # Store the complete word at its ending node
        self.word = None

class Solution:
    def findWords(self, board, words):
        # Create the root node of the Trie
        root = TrieNode()
        # Build Trie
        for word in words:
            node = root
            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()
                node = node.children[char]
            node.word = word
        # Handle an empty board
        if not board or not board[0]:
            return []
        # Find the number of rows and columns
        rows = len(board)
        cols = len(board[0])
        # Store all discovered words
        result = []
        def dfs(r, c, parent):
            # Get the current board character
            char = board[r][c]
            # Stop if the character is not in the Trie
            if char not in parent.children:
                return
            # Move to the matching Trie child
            node = parent.children[char]
            # Check whether a complete word ends here
            if node.word is not None:
                result.append(node.word)
                # Prevent finding the same word again
                node.word = None
            # Mark the current cell as visited
            board[r][c] = "#"
            # Explore all four neighboring directions
            for dr, dc in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                nr, nc = r + dr, c + dc
                # Check whether the neighbor is inside the board
                if 0 <= nr < rows and 0 <= nc < cols:
                    # Do not reuse a visited cell
                    if board[nr][nc] != "#":
                        dfs(nr, nc, node)
            # Restore the original board character
            board[r][c] = char
            # Remove exhausted Trie branches
            if node.word is None and not node.children:
                del parent.children[char]
        # Start DFS from every board cell
        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)
        # Return all discovered words
        return result
"""
========================================================
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
A. CREATE THE TRIE NODE CLASS
--------------------------------------------------------
class TrieNode:
Creates a class called TrieNode.
Each object of this class represents one node inside the Trie.
def __init__(self):
This is the constructor.
Python automatically calls it when we create a new TrieNode object.
--------------------------------------------------------
self.children = {}
--------------------------------------------------------
Creates an empty Python dictionary.
It stores connections to child Trie nodes.
The dictionary uses:
KEY = Character
VALUE = Another TrieNode object.
Example:
self.children = {
    "a": TrieNode(),
    "b": TrieNode(),
    "c": TrieNode()
}
Here, each character points to a different TrieNode object.
IMPORTANT:
The values are not all the same object.
Each TrieNode() creates a new object.
Example:
node_a = TrieNode()
node_b = TrieNode()
node_a and node_b are different objects.
WHY DO WE USE A DICTIONARY?
Because we can quickly check whether a character has a corresponding child node.
Example:
if "a" in node.children:
This checks whether the character "a" exists as a child of the current node.
--------------------------------------------------------
self.word = None
--------------------------------------------------------
Stores a complete word when we reach its final Trie node.
Initially:
self.word = None
This means no complete word ends at this node.
Example:
words = ["cat"]
The final node representing "t" stores:
node.word = "cat"
WHY STORE THE COMPLETE WORD?
Because when DFS reaches this node, we can directly add the complete word to the result.
We do not need to reconstruct the word using the characters in the DFS path.
========================================================
B. CREATE THE SOLUTION CLASS
--------------------------------------------------------
class Solution:
Creates the Solution class.
LeetCode commonly uses this class structure.
--------------------------------------------------------
def findWords(self, board, words):
--------------------------------------------------------
Creates the function called findWords.
self:
Refers to the current Solution object.
board:
The 2D character grid.
words:
The list of words we need to find.
Example:
board = [
    ["a", "b"],
    ["c", "d"]
]
words = ["ab", "ac", "bd"]
The function returns a list containing the words that exist on the board.
========================================================
C. CREATE THE ROOT TRIE NODE
--------------------------------------------------------
root = TrieNode()
Creates the first Trie node.
This node represents the starting point of the Trie.
IMPORTANT:
The root does not represent a character.
It is the starting node from which all words are connected.
Example:
words = ["cat", "dog"]
The structure starts like:
              root
             /    \
            c      d
root.children contains:
{
    "c": TrieNode(),
    "d": TrieNode()
}
========================================================
D. BUILD THE TRIE
--------------------------------------------------------
for word in words:
Loops through every word in the input list.
Example:
words = ["cat", "car", "dog"]
The loop processes:
First: "cat"
Second: "car"
Third: "dog"
--------------------------------------------------------
node = root
--------------------------------------------------------
Starts inserting the current word from the root.
IMPORTANT:
We use node as a temporary pointer.
It allows us to move through the Trie without losing the root reference.
Example:
node = root
Initially, node points to the root object.
--------------------------------------------------------
for char in word:
--------------------------------------------------------
Loops through every character in the current word.
Example:
word = "cat"
The loop processes:
char = "c"
char = "a"
char = "t"
--------------------------------------------------------
if char not in node.children:
--------------------------------------------------------
Checks whether the current character already has a child node.
Example:
node.children = {}
Current character:
char = "c"
Check:
"c" not in node.children
Result:
True.
We need to create a new Trie node.
IMPORTANT:
If the character already exists, we reuse its existing Trie node.
This is how Trie shares common prefixes.
--------------------------------------------------------
node.children[char] = TrieNode()
--------------------------------------------------------
Creates a new Trie node and connects it to the current node.
Example:
char = "c"
After:
node.children["c"] = TrieNode()
The current node has a child connected through the character "c".
--------------------------------------------------------
node = node.children[char]
--------------------------------------------------------
Moves the temporary node pointer to the child representing the current character.
Example:
node.children = {
    "c": TrieNode()
}
After:
node = node.children["c"]
The node variable now points to the child representing "c".
IMPORTANT:
We repeat this operation for every character.
Example:
word = "cat"
Step 1:
node moves to "c".
Step 2:
node moves to "a".
Step 3:
node moves to "t".
--------------------------------------------------------
node.word = word
--------------------------------------------------------
After inserting all characters, we store the complete word in the final Trie node.
Example:
word = "cat"
At the final "t" node:
node.word = "cat"
This tells us that a complete word ends here.
IMPORTANT:
We store the word itself, not just True or False.
This makes it easy to add the word to our result.
========================================================
E. HANDLE AN EMPTY BOARD
--------------------------------------------------------
if not board or not board[0]:
    return []
Checks whether the board has no rows or columns.
Examples:
board = []
Or:
board = [[]]
In either case, there are no cells to search.
Therefore:
return []
WHY DO WE CHECK THIS?
Because accessing:
board[0]
would fail if the board has no rows.
========================================================
F. GET THE BOARD DIMENSIONS
--------------------------------------------------------
rows = len(board)
Counts the number of rows.
Example:
board = [
    ["a", "b", "c"],
    ["d", "e", "f"]
]
rows = 2
--------------------------------------------------------
cols = len(board[0])
--------------------------------------------------------
Counts the number of columns.
cols = 3
IMPORTANT:
We assume the board is rectangular, as in the LeetCode problem.
========================================================
G. CREATE THE RESULT LIST
--------------------------------------------------------
result = []
Creates an empty list.
We store every discovered word inside this list.
Example:
result = []
After finding "cat":
result = ["cat"]
After finding "dog":
result = ["cat", "dog"]
========================================================
H. DEFINE THE DFS FUNCTION
--------------------------------------------------------
def dfs(r, c, parent):
Creates a recursive DFS function.
It receives three arguments.
r:
The current row.
c:
The current column.
parent:
The parent Trie node from which we want to find the current board character.
IMPORTANT:
We pass the parent Trie node, not the current Trie node.
Why?
Because we first need to check whether the current board character exists in:
parent.children
If it exists, we move to the matching child.
========================================================
I. GET THE CURRENT BOARD CHARACTER
--------------------------------------------------------
char = board[r][c]
Gets the character at the current board position.
Example:
board = [
    ["a", "b"],
    ["c", "d"]
]
If:
r = 0
c = 1
Then:
char = board[0][1]
char = "b"
========================================================
J. CHECK WHETHER THE CHARACTER EXISTS IN THE TRIE
--------------------------------------------------------
if char not in parent.children:
    return
THIS IS A VERY IMPORTANT OPTIMIZATION.
Checks whether the current board character has a matching child in the current Trie node.
Example:
Suppose:
parent.children = {
    "a": TrieNode(),
    "b": TrieNode()
}
Current character:
char = "c"
Check:
"c" not in parent.children
Result:
True.
Therefore:
return
We immediately stop exploring this path.
WHY?
Because no word in the Trie starts with the current character sequence.
There is no reason to explore its neighbors.
This is one of the main advantages of using a Trie.
========================================================
K. MOVE TO THE MATCHING TRIE CHILD
--------------------------------------------------------
node = parent.children[char]
Moves from the parent Trie node to the child representing the current board character.
Example:
parent.children = {
    "a": TrieNode(),
    "b": TrieNode()
}
char = "a"
After:
node = parent.children["a"]
node points to the Trie node representing "a".
IMPORTANT:
The variable node now represents the Trie path that matches the board path explored so far.
========================================================
L. CHECK WHETHER A COMPLETE WORD EXISTS
--------------------------------------------------------
if node.word is not None:
Checks whether the current Trie node represents the end of a complete word.
Example:
Suppose:
node.word = "cat"
Then:
node.word is not None
Result:
True.
This means we have found a complete word.
--------------------------------------------------------
result.append(node.word)
--------------------------------------------------------
Adds the discovered word to the result list.
Example:
result = []
node.word = "cat"
After:
result.append(node.word)
result = ["cat"]
--------------------------------------------------------
node.word = None
--------------------------------------------------------
Removes the stored word from this Trie node.
IMPORTANT:
We do not delete the entire Trie node.
We only clear the complete-word marker.
WHY?
Because another longer word might share this prefix.
Example:
words = ["cat", "cats"]
When we find "cat":
We set:
node.word = None
But we must preserve the child representing "s".
Otherwise, we would lose the ability to find "cats".
WHY DOES THIS PREVENT DUPLICATES?
The same word might be discovered through multiple valid paths on the board.
After the first discovery:
node.word = None
Therefore, later discoveries will not add the same word again.
========================================================
M. MARK THE CURRENT CELL AS VISITED
--------------------------------------------------------
board[r][c] = "#"
Temporarily changes the current board character to "#".
WHY?
Because the same cell cannot be used twice in one word.
Example:
Original board:
[
    ["a", "b"],
    ["c", "d"]
]
Suppose we are currently visiting:
board[0][0]
Its original character is:
"a"
After:
board[0][0] = "#"
The board becomes:
[
    ["#", "b"],
    ["c", "d"]
]
If DFS tries to revisit this cell during the current path, it sees "#".
We skip it.
IMPORTANT:
The problem uses lowercase English letters.
Therefore, "#" can safely represent a visited cell.
========================================================
N. EXPLORE ALL FOUR DIRECTIONS
--------------------------------------------------------
for dr, dc in ((0, 1), (0, -1), (1, 0), (-1, 0)):
This loop explores the four neighboring directions.
Each pair represents a change in row and column.
Direction 1:
(0, 1)
Move right.
Direction 2:
(0, -1)
Move left.
Direction 3:
(1, 0)
Move down.
Direction 4:
(-1, 0)
Move up.
IMPORTANT:
dr means change in row.
dc means change in column.
--------------------------------------------------------
nr, nc = r + dr, c + dc
--------------------------------------------------------
Calculates the neighboring cell's coordinates.
nr:
New row.
nc:
New column.
Example:
Current position:
r = 1
c = 1
Move right:
dr = 0
dc = 1
Calculation:
nr = 1 + 0 = 1
nc = 1 + 1 = 2
New position:
(1, 2)
========================================================
O. CHECK BOARD BOUNDARIES
--------------------------------------------------------
if 0 <= nr < rows and 0 <= nc < cols:
Checks whether the neighboring cell exists inside the board.
We need two conditions.
CONDITION 1:
0 <= nr < rows
The new row must be between zero and rows - 1.
CONDITION 2:
0 <= nc < cols
The new column must be between zero and cols - 1.
Example:
rows = 2
cols = 2
Valid positions:
(0, 0)
(0, 1)
(1, 0)
(1, 1)
Invalid position:
(2, 1)
Because row 2 does not exist.
========================================================
P. PREVENT REUSING A VISITED CELL
--------------------------------------------------------
if board[nr][nc] != "#":
Checks whether the neighboring cell has already been visited in the current DFS path.
If the cell contains "#":
It has already been visited.
We skip it.
If it contains a normal character:
We can explore it.
========================================================
Q. RECURSIVE DFS CALL
--------------------------------------------------------
dfs(nr, nc, node)
Calls DFS again using the neighboring cell.
IMPORTANT:
We pass node as the new parent Trie node.
Why?
Because the current character has already been matched with this Trie node.
The next board character must be matched against the children of this node.
Example:
Board path:
a -> b -> c
Trie path:
root -> a -> b -> c
After matching "a":
node represents "a".
We call DFS for "b" using the "a" node.
After matching "b":
node represents "b".
We call DFS for "c" using the "b" node.
This ensures that the board path and Trie path always match.
========================================================
R. RESTORE THE ORIGINAL BOARD CHARACTER
--------------------------------------------------------
board[r][c] = char
Restores the character that we temporarily changed to "#".
Example:
Before marking:
board[0][0] = "a"
During DFS:
board[0][0] = "#"
After exploring all neighbors:
board[0][0] = "a"
WHY IS THIS IMPORTANT?
Because another DFS path might need the same cell.
We only prevent cell reuse within one individual word-search path.
We do not permanently remove cells from the board.
This is BACKTRACKING.
========================================================
S. REMOVE EXHAUSTED TRIE BRANCHES
--------------------------------------------------------
if node.word is None and not node.children:
Checks whether the current Trie node is no longer useful.
There are two conditions.
CONDITION 1:
node.word is None
No complete word ends at this node anymore.
CONDITION 2:
not node.children
The node has no remaining child nodes.
If both conditions are true:
This Trie node cannot produce another word.
Therefore, we can remove it.
--------------------------------------------------------
del parent.children[char]
--------------------------------------------------------
Removes the current Trie child from its parent.
Example:
parent.children = {
    "a": TrieNode(),
    "b": TrieNode()
}
Suppose:
char = "a"
If the "a" branch is completely exhausted:
After:
del parent.children["a"]
The dictionary becomes:
{
    "b": TrieNode()
}
IMPORTANT:
Why do we use parent.children instead of root.children?
Because the current node might be several levels below the root.
Example:
root -> a -> b -> c
If the "c" node becomes exhausted, we must remove "c" from the children of "b".
We must not try to remove it directly from root.
WHY IS THIS SAFE?
We only delete the node when:
1. It does not represent an undiscovered word.
2. It has no children.
Therefore, no remaining word depends on that node.
This is called TRIE PRUNING.
========================================================
T. START DFS FROM EVERY BOARD CELL
--------------------------------------------------------
for r in range(rows):
Loops through every row.
--------------------------------------------------------
for c in range(cols):
--------------------------------------------------------
Loops through every column in the current row.
Together, these loops visit every board cell.
Example:
board = [
    ["a", "b"],
    ["c", "d"]
]
The starting positions are:
(0, 0)
(0, 1)
(1, 0)
(1, 1)
--------------------------------------------------------
dfs(r, c, root)
--------------------------------------------------------
Starts a new DFS search from the current cell.
We pass root because every new search starts from the beginning of the Trie.
IMPORTANT:
We must start from every board cell because a word can begin anywhere.
========================================================
U. RETURN THE RESULT
--------------------------------------------------------
return result
Returns all discovered words.
Example:
result = ["oath", "eat"]
The function returns:
["oath", "eat"]
========================================================
6. COMPLETE DRY RUN
--------------------------------------------------------
Input:
board = [
    ["o", "a", "a", "n"],
    ["e", "t", "a", "e"],
    ["i", "h", "k", "r"],
    ["i", "f", "l", "v"]
]
words = ["oath", "pea", "eat", "rain"]
--------------------------------------------------------
STEP 1: BUILD THE TRIE
--------------------------------------------------------
We insert:
"oath"
"pea"
"eat"
"rain"
The Trie contains four word paths.
Example:
root
 |
 o
 |
 a
 |
 t
 |
 h*
The * represents the end of "oath".
Another branch:
root
 |
 e
 |
 a
 |
 t*
The * represents the end of "eat".
The other branches represent "pea" and "rain".
--------------------------------------------------------
STEP 2: INITIALIZE THE VARIABLES
--------------------------------------------------------
rows = 4
cols = 4
result = []
--------------------------------------------------------
STEP 3: START DFS AT POSITION (0, 0)
--------------------------------------------------------
Current position:
r = 0
c = 0
Current character:
char = "o"
Check:
"o" in root.children
TRUE.
Move to the Trie child representing "o".
node = root.children["o"]
Check:
node.word is not None
FALSE.
The word is not complete yet.
Mark the board cell:
board[0][0] = "#"
Board becomes:
[
    ["#", "a", "a", "n"],
    ["e", "t", "a", "e"],
    ["i", "h", "k", "r"],
    ["i", "f", "l", "v"]
]
--------------------------------------------------------
STEP 4: EXPLORE THE NEIGHBORS OF "o"
--------------------------------------------------------
The character "o" is at:
(0, 0)
Possible directions:
Right: (0, 1)
Left:  (0, -1)
Down:  (1, 0)
Up:    (-1, 0)
RIGHT:
Position (0, 1) contains "a".
Check:
"a" exists in the current Trie node.
TRUE.
Move to the "a" Trie node.
--------------------------------------------------------
STEP 5: EXPLORE THE NEIGHBORS OF "a"
--------------------------------------------------------
Current board path:
o -> a
Current position:
(0, 1)
The character is "a".
Mark it as visited.
Explore its neighbors.
DOWN:
Position (1, 1) contains "t".
However, the next Trie character must be "t".
The current Trie node expects "t".
Therefore, this direction matches.
Move to the "t" Trie node.
--------------------------------------------------------
STEP 6: EXPLORE THE NEIGHBORS OF "t"
--------------------------------------------------------
Current board path:
o -> a -> t
Current position:
(1, 1)
The character is "t".
Explore its neighbors.
DOWN:
Position (2, 1) contains "h".
The Trie expects "h".
TRUE.
Move to the "h" Trie node.
--------------------------------------------------------
STEP 7: FIND THE COMPLETE WORD
--------------------------------------------------------
Current board path:
o -> a -> t -> h
Current Trie node:
node.word = "oath"
Check:
node.word is not None
TRUE.
Add the word:
result.append("oath")
Now:
result = ["oath"]
Set:
node.word = None
This prevents finding "oath" again.
--------------------------------------------------------
STEP 8: BACKTRACK
--------------------------------------------------------
After exploring the "h" node:
Restore its original character.
Then return to the previous cell.
Restore "t".
Then restore "a".
Then restore "o".
The board returns to its original state.
IMPORTANT:
The board is restored because we need to search for other words.
--------------------------------------------------------
STEP 9: FIND "eat"
--------------------------------------------------------
Eventually, DFS starts from:
Position (1, 3)
Character:
"e"
The Trie contains "e".
Move to the matching Trie node.
Explore its neighbors.
LEFT:
Position (1, 2) contains "a".
The Trie expects "a".
Move to the "a" node.
LEFT:
Position (1, 1) contains "t".
The Trie expects "t".
Move to the "t" node.
Now:
node.word = "eat"
We found another complete word.
Add it:
result = ["oath", "eat"]
Set:
node.word = None
--------------------------------------------------------
STEP 10: CHECK THE REMAINING WORDS
--------------------------------------------------------
"pea":
No valid board path constructs this word.
"rain":
No valid board path constructs this word.
Therefore, they are not added.
--------------------------------------------------------
FINAL RESULT
--------------------------------------------------------
result = ["oath", "eat"]
return result
========================================================
7. WHY TRIE + DFS IS BETTER THAN SEARCHING
   EVERY WORD SEPARATELY
--------------------------------------------------------
There are two possible approaches.
APPROACH 1: DFS FOR EVERY WORD
For each word:
1. Start DFS from every board cell.
2. Search for the complete word.
3. Repeat for the next word.
Problem:
Many words can share the same prefixes.
Example:
words = ["apple", "application", "apply"]
All words share:
"appl"
Searching each word separately can repeat many of the same path explorations.
--------------------------------------------------------
APPROACH 2: TRIE + DFS
--------------------------------------------------------
First, store all words in one Trie.
Then start DFS from the board.
At each cell:
1. Check whether the character exists in the Trie.
2. If not, stop immediately.
3. If yes, continue exploring.
Example:
words = ["apple", "application", "apply"]
The shared prefix "appl" is stored once.
All three words can use the same Trie prefix.
WHY IS THIS BETTER?
The Trie allows us to search multiple words at the same time.
We do not need to restart an independent search for every word.
IMPORTANT:
The worst-case time complexity can still be large because DFS explores possible paths on the board.
However, the Trie reduces unnecessary exploration by stopping paths that do not match any prefix.
========================================================
8. TIME COMPLEXITY
--------------------------------------------------------
Let:
M = Number of rows in the board.
N = Number of columns in the board.
W = Number of words.
L = Maximum length of a word.
S = Total number of characters across all words.
--------------------------------------------------------
PART 1: BUILDING THE TRIE
--------------------------------------------------------
We visit every character in every word once.
Example:
words = ["cat", "dog"]
Total characters:
3 + 3 = 6
Each character is inserted into the Trie.
Therefore:
TIME COMPLEXITY = O(S)
Where:
S = Sum of the lengths of all words.
--------------------------------------------------------
PART 2: DFS SEARCH
--------------------------------------------------------
We start DFS from every board cell.
Number of starting cells:
M * N
From each cell, we can explore at most four directions.
However, we cannot immediately return to the previous cell because it is marked as visited.
Therefore:
1. The first movement has at most 4 choices.
2. Every later movement has at most 3 choices.
For a maximum word length L, a loose upper bound on the search is:
O(M * N * 4 * 3^(L - 1))
The Trie can reduce this work because DFS stops when a character sequence is not a Trie prefix.
Trie pruning can reduce the search further.
IMPORTANT:
The actual runtime depends on:
1. Board dimensions.
2. Word lengths.
3. Number of shared prefixes.
4. Character distribution on the board.
5. How quickly paths stop matching the Trie.
--------------------------------------------------------
TOTAL TIME COMPLEXITY
--------------------------------------------------------
Trie construction:
O(S)
DFS search upper bound:
O(M * N * 4 * 3^(L - 1))
Therefore, a useful upper-bound description is:
O(S + M * N * 4 * 3^(L - 1))
This is a worst-case search bound, not a guarantee that every possible path will be explored.
========================================================
9. SPACE COMPLEXITY
--------------------------------------------------------
SPACE COMPLEXITY = O(S + L + K)
Where:
S = Total number of characters across all words.
L = Maximum word length.
K = Total number of characters stored in the returned words.
--------------------------------------------------------
PART 1: TRIE
--------------------------------------------------------
The Trie stores the characters of the input words.
In the worst case, it contains O(S) nodes.
Therefore:
Trie space = O(S)
--------------------------------------------------------
PART 2: DFS RECURSION
--------------------------------------------------------
The DFS function can go as deep as the maximum word length.
We cannot reuse a board cell within one path.
Therefore, the maximum recursion depth is:
O(min(M * N, L))
--------------------------------------------------------
PART 3: RESULT
--------------------------------------------------------
The result list stores all discovered words.
If the returned words contain K characters in total:
Result space = O(K)
--------------------------------------------------------
TOTAL SPACE
--------------------------------------------------------
Trie: O(S)
DFS recursion: O(min(M * N, L))
Result: O(K)
Therefore:
SPACE COMPLEXITY = O(S + L + K)
The simplified auxiliary-space description, excluding the returned result, is:
O(S + L)
IMPORTANT:
The algorithm temporarily modifies the board but restores it after each DFS path.
It does not create another board-sized visited matrix.
========================================================
10. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: EMPTY BOARD
Input:
board = []
words = ["cat"]
Expected:
[]
Reason:
There are no cells to search.
--------------------------------------------------------
EDGE CASE 2: EMPTY WORD LIST
--------------------------------------------------------
Input:
board = [["a", "b"]]
words = []
Expected:
[]
Reason:
There are no words to find.
--------------------------------------------------------
EDGE CASE 3: ONE CELL
--------------------------------------------------------
Input:
board = [["a"]]
words = ["a", "b"]
Expected:
["a"]
Reason:
The board contains only one character.
Only "a" exists.
--------------------------------------------------------
EDGE CASE 4: WORD DOES NOT EXIST
--------------------------------------------------------
Input:
board = [
    ["a", "b"],
    ["c", "d"]
]
words = ["xyz"]
Expected:
[]
Reason:
No board path starts with "x".
--------------------------------------------------------
EDGE CASE 5: SAME CHARACTER REPEATED
--------------------------------------------------------
Input:
board = [
    ["a", "a"],
    ["a", "a"]
]
words = ["aaa"]
Expected:
["aaa"]
Reason:
Three neighboring cells can form "aaa".
We cannot use the same cell twice.
--------------------------------------------------------
EDGE CASE 6: CELL REUSE IS REQUIRED
--------------------------------------------------------
Input:
board = [
    ["a", "b"],
    ["c", "d"]
]
words = ["abca"]
Expected:
[]
Reason:
Constructing this word would require returning to the original "a" cell.
We cannot reuse that cell.
--------------------------------------------------------
EDGE CASE 7: WORDS SHARE A PREFIX
--------------------------------------------------------
Input:
board = [
    ["c", "a", "t"],
    ["x", "x", "s"]
]
words = ["cat", "cats", "car"]
Expected:
["cat", "cats"]
Reason:
"cat" and "cats" share the prefix "cat".
Both exist.
"car" does not exist.
--------------------------------------------------------
EDGE CASE 8: DUPLICATE WORDS IN INPUT
--------------------------------------------------------
Input:
board = [
    ["a", "b"],
    ["c", "d"]
]
words = ["ab", "ab", "ac"]
Expected:
["ab", "ac"]
Reason:
The Trie stores the same word-ending marker for duplicate words.
The word is added only once.
--------------------------------------------------------
EDGE CASE 9: WORD LONGER THAN BOARD
--------------------------------------------------------
Input:
board = [
    ["a", "b"],
    ["c", "d"]
]
words = ["abcdefgh"]
Expected:
[]
Reason:
A word cannot contain more cells than the board has available.
--------------------------------------------------------
EDGE CASE 10: SINGLE ROW
--------------------------------------------------------
Input:
board = [
    ["a", "b", "c", "d"]
]
words = ["abc", "abcd", "ac"]
Expected:
["abc", "abcd"]
Reason:
We can move horizontally.
We cannot move diagonally from "a" to "c".
========================================================
11. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
Input:
board = [
    ["o", "a", "a", "n"],
    ["e", "t", "a", "e"],
    ["i", "h", "k", "r"],
    ["i", "f", "l", "v"]
]
words = ["oath", "pea", "eat", "rain"]
Expected:
{"oath", "eat"}
--------------------------------------------------------
Test 2:
--------------------------------------------------------
Input:
board = [
    ["a", "b"],
    ["c", "d"]
]
words = ["abcb"]
Expected:
set()
--------------------------------------------------------
Test 3:
--------------------------------------------------------
Input:
board = [["a"]]
words = ["a", "b"]
Expected:
{"a"}
--------------------------------------------------------
Test 4:
--------------------------------------------------------
Input:
board = [
    ["c", "a", "t"],
    ["x", "x", "s"]
]
words = ["cat", "cats", "car"]
Expected:
{"cat", "cats"}
--------------------------------------------------------
Test 5:
--------------------------------------------------------
Input:
board = [
    ["a", "b"],
    ["c", "d"]
]
words = ["ab", "ac", "ad"]
Expected:
{"ab", "ac"}
--------------------------------------------------------
Test 6:
--------------------------------------------------------
Input:
board = [
    ["a", "a"],
    ["a", "a"]
]
words = ["aaa", "aaaa", "aaaaa"]
Expected:
{"aaa", "aaaa"}
--------------------------------------------------------
Test 7:
--------------------------------------------------------
Input:
board = []
words = ["cat"]
Expected:
set()
--------------------------------------------------------
Test 8:
--------------------------------------------------------
Input:
board = [
    ["a", "b", "c", "d"]
]
words = ["abc", "abcd", "ac"]
Expected:
{"abc", "abcd"}
--------------------------------------------------------
Test 9:
--------------------------------------------------------
Input:
board = [
    ["a", "b"],
    ["c", "d"]
]
words = []
Expected:
set()
--------------------------------------------------------
Test 10:
--------------------------------------------------------
Input:
board = [
    ["a", "b"],
    ["c", "d"]
]
words = ["xyz", "abc", "abd"]
Expected:
set()
--------------------------------------------------------
Test 11:
--------------------------------------------------------
Input:
board = [
    ["a", "b"],
    ["c", "d"]
]
words = ["ab", "ab", "ac"]
Expected:
{"ab", "ac"}
--------------------------------------------------------
Test 12:
--------------------------------------------------------
Input:
board = [
    ["a", "b", "c"],
    ["d", "e", "f"],
    ["g", "h", "i"]
]
words = ["abe", "abef", "cfi", "adg", "beh"]
Expected:
{"abe", "abef", "cfi", "adg", "beh"}
--------------------------------------------------------
Test 13:
--------------------------------------------------------
Input:
board = [
    ["a", "b"],
    ["c", "d"]
]
words = ["abcd"]
Expected:
set()
--------------------------------------------------------
Test 14:
--------------------------------------------------------
Input:
board = [
    ["a", "b", "c"],
    ["d", "e", "f"]
]
words = ["abc", "def", "ad", "be", "cf"]
Expected:
{"abc", "def", "ad", "be", "cf"}
--------------------------------------------------------
Test 15:
--------------------------------------------------------
Input:
board = [
    ["a", "b"],
    ["c", "d"]
]
words = ["a", "b", "c", "d", "ab", "ac"]
Expected:
{"a", "b", "c", "d", "ab", "ac"}
========================================================
12. IMPORTANT DIFFERENCES BETWEEN TRIE AND DFS
--------------------------------------------------------
TRIE:
A data structure used to store all the words.
Its purpose is to check whether a character sequence is a prefix of any target word.
DFS:
An algorithm used to explore the board.
Its purpose is to find possible paths through neighboring cells.
BACKTRACKING:
A technique used to undo a previous choice.
Its purpose is to restore the board after exploring a path.
TRIE PRUNING:
A technique used to remove unnecessary Trie nodes.
Its purpose is to avoid searching branches that cannot produce any additional words.
IMPORTANT:
These concepts work together.
Trie tells us which paths are worth exploring.
DFS explores those paths.
Backtracking prevents cell reuse.
Trie pruning removes exhausted search branches.
========================================================
13. COMMON MISTAKES
--------------------------------------------------------
MISTAKE 1:
Using only DFS without a Trie.
Problem:
We repeat searches for every individual word.
Solution:
Build one Trie and search multiple words together.
--------------------------------------------------------
MISTAKE 2:
Forgetting to mark visited cells.
Problem:
DFS might reuse the same cell within one word.
Solution:
board[r][c] = "#"
--------------------------------------------------------
MISTAKE 3:
Forgetting to restore the board.
Problem:
Other search paths might incorrectly skip cells.
Solution:
board[r][c] = char
--------------------------------------------------------
MISTAKE 4:
Passing the wrong Trie node.
Problem:
The next character might be checked against the wrong Trie level.
Solution:
Pass node when recursively exploring neighbors.
--------------------------------------------------------
MISTAKE 5:
Adding duplicate words.
Problem:
The same word might be discovered through different board paths.
Solution:
node.word = None
--------------------------------------------------------
MISTAKE 6:
Deleting a Trie node from the wrong parent.
Problem:
A node can exist several levels below root.
Solution:
del parent.children[char]
--------------------------------------------------------
MISTAKE 7:
Using diagonal movement.
Problem:
The question allows only four directions.
Solution:
Use:
((0, 1), (0, -1), (1, 0), (-1, 0))
--------------------------------------------------------
MISTAKE 8:
Using return immediately after finding a word.
Problem:
A shorter word can be a prefix of a longer word.
Example:
words = ["cat", "cats"]
After finding "cat", we must continue searching for "cats".
Solution:
Set node.word = None and continue DFS.
========================================================
14. MY LEARNING CHECKLIST
========================================================
[ ] I understand the Word Search II problem.
[ ] I understand how horizontal movement works.
[ ] I understand how vertical movement works.
[ ] I understand why diagonal movement is not allowed.
[ ] I understand why a cell cannot be reused.
[ ] I understand what a Trie is.
[ ] I understand what a TrieNode represents.
[ ] I understand why children is a dictionary.
[ ] I understand why word is initially None.
[ ] I understand why we create a root Trie node.
[ ] I understand how words are inserted into a Trie.
[ ] I understand why common prefixes share nodes.
[ ] I understand what DFS means.
[ ] I understand what backtracking means.
[ ] I understand what Trie pruning means.
[ ] I understand why we use a result list.
[ ] I understand how rows = len(board) works.
[ ] I understand how cols = len(board[0]) works.
[ ] I understand why we check for an empty board.
[ ] I understand the DFS parameters r, c, and parent.
[ ] I understand how board[r][c] gets a character.
[ ] I understand why we check char in parent.children.
[ ] I understand how node = parent.children[char] works.
[ ] I understand how node.word identifies a complete word.
[ ] I understand why we set node.word = None.
[ ] I understand how board[r][c] = "#" marks a cell.
[ ] I understand the four movement directions.
[ ] I understand what dr and dc represent.
[ ] I understand how nr and nc are calculated.
[ ] I understand how board boundary checks work.
[ ] I understand why we pass node into recursive DFS.
[ ] I understand why we restore the original character.
[ ] I understand why Trie pruning is useful.
[ ] I understand why we delete from parent.children.
[ ] I understand why DFS starts from every board cell.
[ ] I understand why Trie + DFS is better than searching every word separately.
[ ] I understand Trie construction time complexity.
[ ] I understand the DFS worst-case time complexity.
[ ] I understand the Trie space complexity.
[ ] I understand DFS recursion space complexity.
[ ] I understand the difference between auxiliary space and returned result space.
[ ] I can explain the complete dry run.
[ ] I can write this solution without looking.
========================================================
"""

# ------------------------------------------------------
# TESTING THE SOLUTION
# ------------------------------------------------------
solution = Solution()
test_cases = [
    (
        [
            ["o", "a", "a", "n"],
            ["e", "t", "a", "e"],
            ["i", "h", "k", "r"],
            ["i", "f", "l", "v"]
        ],
        ["oath", "pea", "eat", "rain"],
        {"oath", "eat"}
    ),
    (
        [
            ["a", "b"],
            ["c", "d"]
        ],
        ["abcb"],
        set()
    ),
    (
        [["a"]],
        ["a", "b"],
        {"a"}
    ),
    (
        [
            ["c", "a", "t"],
            ["x", "x", "s"]
        ],
        ["cat", "cats", "car"],
        {"cat", "cats"}
    ),
    (
        [
            ["a", "b"],
            ["c", "d"]
        ],
        ["ab", "ac", "ad"],
        {"ab", "ac"}
    ),
    (
        [
            ["a", "a"],
            ["a", "a"]
        ],
        ["aaa", "aaaa", "aaaaa"],
        {"aaa", "aaaa"}
    ),
    (
        [],
        ["cat"],
        set()
    ),
    (
        [
            ["a", "b", "c", "d"]
        ],
        ["abc", "abcd", "ac"],
        {"abc", "abcd"}
    ),
    (
        [
            ["a", "b"],
            ["c", "d"]
        ],
        [],
        set()
    ),
    (
        [
            ["a", "b"],
            ["c", "d"]
        ],
        ["xyz", "abc", "abd"],
        set()
    ),
    (
        [
            ["a", "b"],
            ["c", "d"]
        ],
        ["ab", "ab", "ac"],
        {"ab", "ac"}
    ),
    (
        [
            ["a", "b", "c"],
            ["d", "e", "f"],
            ["g", "h", "i"]
        ],
        ["abe", "abef", "cfi", "adg", "beh"],
        {"abe", "abef", "cfi", "adg", "beh"}
    ),
    (
        [
            ["a", "b"],
            ["c", "d"]
        ],
        ["abcd"],
        set()
    ),
    (
        [
            ["a", "b", "c"],
            ["d", "e", "f"]
        ],
        ["abc", "def", "ad", "be", "cf"],
        {"abc", "def", "ad", "be", "cf"}
    ),
    (
        [
            ["a", "b"],
            ["c", "d"]
        ],
        ["a", "b", "c", "d", "ab", "ac"],
        {"a", "b", "c", "d", "ab", "ac"}
    )
]
passed = 0
print("WORD SEARCH II - TEST RESULTS")
print("----------------------------------------------")
for index, (board, words, expected) in enumerate(test_cases, 1):
    # Make a copy because the algorithm temporarily modifies the board during DFS
    board_copy = [row[:] for row in board]
    # Execute the solution
    result = solution.findWords(board_copy, words)
    # Compare sets because result ordering is not fixed
    actual = set(result)
    print("Test:", index)
    print("Words:", words)
    print("Expected:", expected)
    print("Actual:", actual)
    if actual == expected:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("----------------------------------------------")
print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")