
"""
========================================================
PROBLEM: KTH LARGEST ELEMENT IN A STREAM
TOPIC: HEAP / PRIORITY QUEUE
APPROACH: MIN-HEAP OF SIZE K
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Design a class that finds the kth largest element in a stream of integers.
We receive two inputs:
1. k: The position of the largest element we want to find.
2. nums: The initial list of integers.
We must implement two methods:
1. KthLargest(k, nums): Initializes the object with k and the initial numbers.
2. add(val): Adds a new integer to the stream and returns the kth largest element.
IMPORTANT:
We are looking for the kth largest element in sorted order.
We do NOT look for the kth distinct element.
Duplicate values are counted separately.
Example:
nums = [4, 5, 8, 2]
Sorted in descending order:
[8, 5, 4, 2]
If k = 3:
The 1st largest = 8
The 2nd largest = 5
The 3rd largest = 4
Therefore:
Kth largest = 4
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
k = 3
nums = [4, 5, 8, 2]
Operations:
add(3)
add(5)
add(10)
add(9)
add(4)
Output:
[4, 5, 5, 8, 8]
Explanation:
INITIAL STREAM:
[4, 5, 8, 2]
Sorted descending:
[8, 5, 4, 2]
3rd largest = 4
OPERATION 1:
add(3)
New stream:
[4, 5, 8, 2, 3]
Sorted descending:
[8, 5, 4, 3, 2]
3rd largest = 4
OPERATION 2:
add(5)
New stream:
[4, 5, 8, 2, 3, 5]
Sorted descending:
[8, 5, 5, 4, 3, 2]
3rd largest = 5
OPERATION 3:
add(10)
New stream:
[4, 5, 8, 2, 3, 5, 10]
Sorted descending:
[10, 8, 5, 5, 4, 3, 2]
3rd largest = 5
OPERATION 4:
add(9)
New stream:
[4, 5, 8, 2, 3, 5, 10, 9]
Sorted descending:
[10, 9, 8, 5, 5, 4, 3, 2]
3rd largest = 8
OPERATION 5:
add(4)
New stream:
[4, 5, 8, 2, 3, 5, 10, 9, 4]
Sorted descending:
[10, 9, 8, 5, 5, 4, 4, 3, 2]
3rd largest = 8
FINAL OUTPUT:
[4, 5, 5, 8, 8]
3. MY APPROACH: MIN-HEAP OF SIZE K
--------------------------------------------------------
I use one main data structure:
1. MIN-HEAP
A Min-Heap is a binary tree where the smallest element is always at the root.
In Python, we use the heapq module to implement a Min-Heap.
IMPORTANT:
We only keep the K LARGEST elements inside our heap.
We do NOT store every element from the stream.
For example:
k = 3
Suppose the stream contains:
[4, 5, 8, 2]
The three largest elements are:
[4, 5, 8]
Our Min-Heap contains:
[4, 5, 8]
The smallest element is at the root:
heap[0] = 4
Why is this important?
Because we only need the third largest element.
If we keep exactly three largest elements, the smallest among those three is the third largest element overall.
Therefore:
heap[0] = kth largest element
IMPORTANT HEAP PROPERTY:
The root is the smallest element.
The heap does not need to be completely sorted.
Example:
heap = [4, 8, 5]
The root is 4.
The remaining elements do not need to appear in sorted order.
MY STEPS:
1. Import the heapq module.
2. Create a class called KthLargest.
3. Initialize k and an empty Min-Heap.
4. Insert the initial numbers by calling add().
5. When add(val) is called:
   a. Check whether the heap contains fewer than k elements.
   b. If yes, insert the new value.
   c. Otherwise, compare val with the smallest heap element.
   d. If val is larger, remove the smallest element.
   e. Insert the new value.
   f. If val is not larger, ignore it.
6. Return heap[0].
7. Continue processing new stream values.
WHY DO WE USE A MIN-HEAP?
We need to maintain the K largest elements.
The smallest element among these K elements is exactly the kth largest element.
The Min-Heap allows us to access this smallest element in O(1) time.
4. PYTHON SOLUTION
--------------------------------------------------------
"""
import heapq
class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        # Store the position of the largest element we want
        self.k = k
        # Create an empty Min-Heap
        self.minHeap = []
        # Add all initial numbers to the heap
        for num in nums:
            self.add(num)
    def add(self, val: int) -> int:
        # If the heap contains fewer than k elements
        if len(self.minHeap) < self.k:
            # Insert the new value into the heap
            heapq.heappush(self.minHeap, val)
        # Otherwise, check whether the new value is larger
        elif val > self.minHeap[0]:
            # Remove the smallest element
            heapq.heappop(self.minHeap)
            # Insert the new value
            heapq.heappush(self.minHeap, val)
        # Return the kth largest element
        return self.minHeap[0]
"""
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
A. IMPORT THE HEAPQ MODULE
--------------------------------------------------------
import heapq
Imports Python's built-in heapq module.
We use this module to implement a Min-Heap.
A heap is a special data structure that allows us to efficiently access and remove the smallest element.
Python's heapq implements a Min-Heap by default.
IMPORTANT:
In Java:
PriorityQueue<Integer> minHeap = new PriorityQueue<>(k);
In Python:
minHeap = []
Python does not automatically create a heap when we create an empty list.
We use heapq operations to maintain the heap property.
B. CREATE THE CLASS
--------------------------------------------------------
class KthLargest:
Creates a class called KthLargest.
A class is a blueprint for creating objects.
Each object will maintain its own:
1. k
2. minHeap
This allows the object to remember the stream state between multiple add() calls.
C. INITIALIZE THE OBJECT
--------------------------------------------------------
def __init__(self, k: int, nums: list[int]):
This is the constructor of the class.
Python automatically calls __init__ when we create a new object.
Example:
kthLargest = KthLargest(3, [4, 5, 8, 2])
Python automatically executes __init__.
Let's understand each part.
self:
Refers to the current object.
k:
The position of the largest element we want.
nums:
The initial list of integers.
int:
Means k is an integer.
list[int]:
Means nums is a list of integers.
D. STORE K
--------------------------------------------------------
self.k = k
Stores the value of k inside the current object.
Example:
k = 3
After:
self.k = k
We have:
self.k = 3
WHY USE self?
Because we need to access k later inside add().
Without storing it in the object, add() would not automatically know the value of k.
E. CREATE THE MIN-HEAP
--------------------------------------------------------
self.minHeap = []
Creates an empty Python list.
We will use this list as a Min-Heap.
IMPORTANT:
The heap will contain at most k elements.
Example:
self.k = 3
The heap can contain:
[]
[4]
[4, 5]
[4, 5, 8]
It cannot contain more than three elements.
WHY?
Because we only need the three largest elements.
F. INSERT THE INITIAL NUMBERS
--------------------------------------------------------
for num in nums:
Visits every integer in the initial list.
Example:
nums = [4, 5, 8, 2]
The loop visits:
Iteration 1: num = 4
Iteration 2: num = 5
Iteration 3: num = 8
Iteration 4: num = 2
G. CALL self.add(num)
--------------------------------------------------------
self.add(num)
Calls the add() method using the current object.
IMPORTANT:
We reuse the same add() method for two purposes:
1. Adding initial numbers.
2. Adding new numbers from future stream operations.
This avoids writing the heap logic twice.
Example:
nums = [4, 5, 8, 2]
The constructor effectively performs:
self.add(4)
self.add(5)
self.add(8)
self.add(2)
Each number follows the same heap insertion rules.
WHY IS THIS GOOD ENGINEERING?
We avoid duplicating code.
If we change the heap maintenance logic inside add(), the constructor automatically uses the updated logic.
H. DEFINE THE ADD METHOD
--------------------------------------------------------
def add(self, val: int) -> int:
Creates a method called add.
It receives one new integer called val.
Example:
add(10)
Here:
val = 10
The method returns an integer.
The returned integer represents the kth largest element.
I. CHECK THE CURRENT HEAP SIZE
--------------------------------------------------------
if len(self.minHeap) < self.k:
len():
Returns the number of elements in the heap.
self.minHeap:
Our Min-Heap.
self.k:
The maximum number of elements we want to maintain.
This condition asks:
Does the heap currently contain fewer than k elements?
Example:
self.k = 3
self.minHeap = [4, 5]
len(self.minHeap) = 2
Comparison:
2 < 3
Result:
True.
We still need one more element before the heap contains three elements.
J. INSERT A VALUE INTO THE MIN-HEAP
--------------------------------------------------------
heapq.heappush(self.minHeap, val)
heappush() inserts a new element into the heap.
It also rearranges the heap when necessary to maintain the Min-Heap property.
Example:
self.minHeap = [4, 8]
val = 5
After:
heapq.heappush(self.minHeap, 5)
The heap becomes:
[4, 8, 5]
IMPORTANT:
The smallest element is at index 0.
Therefore:
self.minHeap[0] = 4
The list is not completely sorted.
K. CHECK WHETHER THE NEW VALUE IS LARGER
--------------------------------------------------------
elif val > self.minHeap[0]:
This condition executes when the heap already contains k elements.
Let's understand both sides.
PART 1:
val
Represents the new incoming number.
PART 2:
self.minHeap[0]
Accesses the smallest element in the Min-Heap.
Remember:
The root of a Min-Heap is always the smallest element.
Example:
self.minHeap = [4, 8, 5]
val = 10
The comparison becomes:
10 > 4
Result:
True.
The new value is larger than the smallest value currently stored in our heap.
Therefore, the new value deserves a place in the K largest elements.
ANOTHER EXAMPLE:
self.minHeap = [4, 8, 5]
val = 2
Comparison:
2 > 4
Result:
False.
The new value is smaller than the current kth largest element.
Therefore, we ignore it.
WHY?
Because adding 2 cannot change the three largest elements.
L. REMOVE THE SMALLEST ELEMENT
--------------------------------------------------------
heapq.heappop(self.minHeap)
Removes and returns the smallest element from the Min-Heap.
Example:
self.minHeap = [4, 8, 5]
After:
heapq.heappop(self.minHeap)
The value 4 is removed.
The remaining heap becomes:
[5, 8]
IMPORTANT:
heappop() automatically rearranges the remaining elements to maintain the Min-Heap property.
WHY REMOVE THE SMALLEST ELEMENT?
Suppose:
k = 3
Current heap:
[4, 8, 5]
New value:
10
The current three largest values are:
[4, 5, 8]
But 10 is larger than 4.
The new three largest values should be:
[5, 8, 10]
Therefore, we remove 4.
M. INSERT THE NEW VALUE
--------------------------------------------------------
heapq.heappush(self.minHeap, val)
After removing the smallest element, we insert the new value.
Example:
Before removal:
[4, 8, 5]
Remove 4:
[5, 8]
Insert 10:
[5, 8, 10]
The heap still contains exactly three elements.
IMPORTANT:
The heap size remains k.
We remove one element and insert one element.
N. RETURN THE KTH LARGEST ELEMENT
--------------------------------------------------------
return self.minHeap[0]
This is the most important line in the solution.
Why?
Because the heap maintains exactly the K largest elements once it has enough elements.
The smallest element among those K elements is the kth largest element in the entire stream.
Example:
k = 3
self.minHeap = [5, 8, 10]
The three largest elements are:
5, 8, 10
Sorted descending:
[10, 8, 5]
The third largest element is:
5
And:
self.minHeap[0] = 5
Therefore:
return self.minHeap[0]
returns the correct answer.
6. COMPLETE DRY RUN
--------------------------------------------------------
Input:
k = 3
nums = [4, 5, 8, 2]
Operations:
add(3)
add(5)
add(10)
add(9)
add(4)
INITIAL STATE:
self.k = 3
self.minHeap = []
CONSTRUCTOR: PROCESS INITIAL NUMBERS
ITERATION 1:
num = 4
Call:
self.add(4)
Check:
len(self.minHeap) < self.k
0 < 3
TRUE.
Insert 4.
Heap:
[4]
ITERATION 2:
num = 5
Call:
self.add(5)
Check:
1 < 3
TRUE.
Insert 5.
Heap:
[4, 5]
ITERATION 3:
num = 8
Call:
self.add(8)
Check:
2 < 3
TRUE.
Insert 8.
Heap:
[4, 5, 8]
ITERATION 4:
num = 2
Call:
self.add(2)
Check:
3 < 3
FALSE.
Execute elif:
2 > self.minHeap[0]
2 > 4
FALSE.
We ignore 2.
Heap remains:
[4, 5, 8]
FINAL INITIAL HEAP:
[4, 5, 8]
The three largest elements are:
4, 5, 8
The third largest element is:
4
NOW PROCESS THE ADD OPERATIONS.
--------------------------------------------------------
OPERATION 1: add(3)
--------------------------------------------------------
Current heap:
[4, 5, 8]
New value:
val = 3
Check:
len(self.minHeap) < self.k
3 < 3
FALSE.
Check:
val > self.minHeap[0]
3 > 4
FALSE.
We ignore 3.
Heap remains:
[4, 5, 8]
Return:
self.minHeap[0] = 4
RESULT:
4
--------------------------------------------------------
OPERATION 2: add(5)
--------------------------------------------------------
Current heap:
[4, 5, 8]
New value:
val = 5
Check:
3 < 3
FALSE.
Check:
5 > 4
TRUE.
Remove the smallest element:
heapq.heappop(self.minHeap)
Removed:
4
Remaining heap:
[5, 8]
Insert 5:
heapq.heappush(self.minHeap, 5)
Heap:
[5, 8, 5]
Return:
self.minHeap[0] = 5
RESULT:
5
IMPORTANT:
We have two values equal to 5.
Both count separately.
--------------------------------------------------------
OPERATION 3: add(10)
--------------------------------------------------------
Current heap:
[5, 8, 5]
New value:
val = 10
Check:
3 < 3
FALSE.
Check:
10 > 5
TRUE.
Remove the smallest element:
heapq.heappop(self.minHeap)
Removed:
5
Remaining heap:
[5, 8]
Insert 10:
heapq.heappush(self.minHeap, 10)
Heap:
[5, 8, 10]
Return:
self.minHeap[0] = 5
RESULT:
5
--------------------------------------------------------
OPERATION 4: add(9)
--------------------------------------------------------
Current heap:
[5, 8, 10]
New value:
val = 9
Check:
3 < 3
FALSE.
Check:
9 > 5
TRUE.
Remove the smallest element:
heapq.heappop(self.minHeap)
Removed:
5
Remaining heap:
[8, 10]
Insert 9:
heapq.heappush(self.minHeap, 9)
Heap:
[8, 10, 9]
Return:
self.minHeap[0] = 8
RESULT:
8
--------------------------------------------------------
OPERATION 5: add(4)
--------------------------------------------------------
Current heap:
[8, 10, 9]
New value:
val = 4
Check:
3 < 3
FALSE.
Check:
4 > 8
FALSE.
We ignore 4.
Heap remains:
[8, 10, 9]
Return:
self.minHeap[0] = 8
RESULT:
8
--------------------------------------------------------
FINAL RESULTS
--------------------------------------------------------
Operation       Returned value
add(3)          4
add(5)          5
add(10)         5
add(9)          8
add(4)          8
FINAL OUTPUT:
[4, 5, 5, 8, 8]
7. WHY THIS IS A MIN-HEAP OF SIZE K
--------------------------------------------------------
A Min-Heap maintains the smallest element at its root.
Our algorithm maintains at most K elements.
Example:
k = 3
Suppose the stream contains:
[4, 5, 8, 2, 3, 10]
The three largest elements are:
[5, 8, 10]
Our Min-Heap contains:
[5, 8, 10]
The root is:
5
Therefore:
The third largest element is 5.
WHY NOT USE A MAX-HEAP?
A Max-Heap gives us the largest element first.
But we need the kth largest element.
Using a Max-Heap would require removing the largest element repeatedly until we reach position k.
That would require additional heap operations.
A Min-Heap of size k gives us the answer directly from its root.
WHY NOT SORT THE ENTIRE STREAM?
We could sort all numbers in descending order.
However, every add() operation would require sorting the complete stream again.
That becomes inefficient as the stream grows.
Our Min-Heap only maintains K elements.
This makes each insertion efficient.
IMPORTANT INVARIANT:
The heap always contains the K largest elements processed so far, once at least K values exist.
This is the key idea behind the entire algorithm.
8. TIME COMPLEXITY
--------------------------------------------------------
INITIALIZATION:
O(N log K)
Where:
N = Number of initial elements.
K = Number of largest elements we maintain.
Why?
The constructor processes every initial number by calling add().
There are N initial numbers.
Each heap insertion or replacement requires O(log K) time because the heap contains at most K elements.
Therefore:
Initialization = O(N log K)
ADD OPERATION:
O(log K)
Each add() operation performs:
1. Heap size check: O(1)
2. Access the root: O(1)
3. heappop(): O(log K)
4. heappush(): O(log K)
In the worst case, both heap operations execute.
Therefore:
O(log K) + O(log K)
Simplified:
O(log K)
IMPORTANT:
If the new value is not larger than the root, we do not modify the heap.
That particular add() operation takes O(1) time.
But the worst-case time complexity is:
TIME COMPLEXITY PER ADD = O(log K)
9. SPACE COMPLEXITY
--------------------------------------------------------
O(K)
Where:
K = Number of largest elements we maintain.
WHY?
Our Min-Heap never contains more than K elements.
Example:
k = 3
Maximum heap size:
3
Even if the stream contains one million numbers, our heap still contains at most three elements.
Therefore:
Heap space = O(K)
OTHER VARIABLES:
self.k: Stores one integer.
val: Stores one integer during an add() call.
These require constant extra space.
TOTAL SPACE COMPLEXITY:
Heap = O(K)
Other variables = O(1)
Therefore:
SPACE COMPLEXITY = O(K)
IMPORTANT:
We do not store the entire stream.
We only store the K largest elements.
10. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: K = 1
Input:
k = 1
nums = [5]
Expected:
add(3) -> 5
add(10) -> 10
Reason:
We need the largest element.
The Min-Heap contains only one element.
Therefore, its root is the largest element.
EDGE CASE 2: EMPTY INITIAL LIST
Input:
k = 3
nums = []
Expected:
The heap starts empty.
When values are added:
add(4)
add(5)
add(8)
The heap gradually becomes:
[4]
[4, 5]
[4, 5, 8]
The kth largest element becomes available after three values have been added.
EDGE CASE 3: DUPLICATE VALUES
Input:
k = 3
nums = [4, 5, 5, 8]
Sorted descending:
[8, 5, 5, 4]
Expected:
3rd largest = 5
IMPORTANT:
Duplicates count separately.
We do not use a set because a set would remove duplicates.
EDGE CASE 4: NEGATIVE NUMBERS
Input:
k = 2
nums = [-5, -2, -8]
Sorted descending:
[-2, -5, -8]
Expected:
2nd largest = -5
The Min-Heap works correctly with negative numbers.
EDGE CASE 5: NEW VALUE IS SMALLER
Input:
k = 3
nums = [4, 5, 8]
Operation:
add(2)
Expected:
4
Reason:
2 is smaller than the current root, 4.
It cannot enter the three largest elements.
Therefore, we ignore it.
EDGE CASE 6: NEW VALUE IS LARGER
Input:
k = 3
nums = [4, 5, 8]
Operation:
add(10)
Expected:
5
Reason:
10 is larger than the smallest heap element, 4.
We remove 4 and insert 10.
New heap:
[5, 8, 10]
The root is 5.
EDGE CASE 7: ALL VALUES ARE EQUAL
Input:
k = 3
nums = [5, 5, 5]
Expected:
5
Reason:
All three elements are equal.
The third largest element is also 5.
EDGE CASE 8: NEW VALUE EQUALS THE ROOT
Input:
k = 3
nums = [4, 5, 8]
Operation:
add(4)
Expected:
4
Reason:
The condition is:
val > self.minHeap[0]
4 > 4
FALSE.
We ignore the new value.
The kth largest element remains 4.
IMPORTANT:
Ignoring an equal value is correct because the returned kth largest value does not change.
11. MY OWN TEST CASES
--------------------------------------------------------
TEST 1:
Input:
k = 3
nums = [4, 5, 8, 2]
Operations:
[3, 5, 10, 9, 4]
Expected:
[4, 5, 5, 8, 8]
TEST 2:
Input:
k = 1
nums = []
Operations:
[-3, -2, -4, 0, 4]
Expected:
[-3, -2, -2, 0, 4]
12. IMPORTANT PYTHON CONCEPTS
--------------------------------------------------------
A. WHAT IS HEAPQ?
heapq is a Python module that implements a Min-Heap.
We import it using:
import heapq
B. WHAT IS HEAPPUSH()?
heapq.heappush(heap, value)
Adds a value to the heap.
It maintains the Min-Heap property.
C. WHAT IS HEAPPOP()?
heapq.heappop(heap)
Removes and returns the smallest element.
It maintains the Min-Heap property after removal.
D. WHAT IS HEAP[0]?
heap[0]
Accesses the smallest element in a Min-Heap.
It does not remove the element.
E. WHAT IS LEN()?
len(heap)
Returns the number of elements in the heap.
Example:
heap = [4, 5, 8]
len(heap) = 3
F. WHAT IS SELF?
self refers to the current object.
Example:
self.minHeap
Accesses the heap belonging to the current object.
G. WHAT IS __INIT__()?
__init__() is the constructor method.
It executes automatically when we create an object.
Example:
kthLargest = KthLargest(3, [4, 5, 8, 2])
H. WHAT IS AN OBJECT?
An object is an instance of a class.
Example:
kthLargest = KthLargest(3, [4, 5, 8, 2])
Here:
KthLargest = Class
kthLargest = Object
The object maintains its own heap and k value.
I. WHAT IS AN INVARIANT?
An invariant is a condition that must remain true throughout an algorithm.
Our important invariant:
The heap contains the K largest values processed so far, provided at least K values exist.
The heap size never exceeds K.
This invariant allows us to return heap[0] as the kth largest element.
13. INTERVIEW QUESTIONS AND ANSWERS
--------------------------------------------------------
QUESTION 1:
Why did you choose a Min-Heap instead of a Max-Heap?
ANSWER:
We need the kth largest element.
A Min-Heap of size K keeps the K largest elements.
The smallest element among those K elements is the kth largest element.
We can access it directly from the root in O(1).
QUESTION 2:
Why do you maintain a heap of size K?
ANSWER:
We only need the K largest elements.
Keeping all stream elements would waste memory.
A heap of size K allows us to maintain the required elements using O(K) space.
QUESTION 3:
Why do you compare val with heap[0]?
ANSWER:
heap[0] is the smallest element among the K largest elements currently stored.
If val is smaller than or equal to heap[0], it cannot improve the kth largest value.
If val is larger, it deserves to enter the heap.
QUESTION 4:
Why do you remove the smallest element before inserting a new larger value?
ANSWER:
The heap must contain at most K elements.
When a new larger value arrives, we remove the smallest existing element and insert the new value.
This keeps the K largest elements.
QUESTION 5:
Why is heap[0] the kth largest element?
ANSWER:
The heap contains the K largest values.
The smallest value among these K values occupies the root of the Min-Heap.
Therefore, that root represents the kth largest value.
QUESTION 6:
What happens when duplicate values arrive?
ANSWER:
Duplicates are counted separately.
A heap allows duplicate values.
We do not use a set because a set removes duplicates.
QUESTION 7:
What is the time complexity of add()?
ANSWER:
O(log K) in the worst case.
Heap insertion and removal each take O(log K).
Accessing the root and checking the heap size take O(1).
QUESTION 8:
What is the space complexity?
ANSWER:
O(K).
The heap never contains more than K elements.
QUESTION 9:
Why not sort the complete stream after every addition?
ANSWER:
Sorting the complete stream repeatedly would be inefficient.
A Min-Heap maintains only the K largest elements.
This allows us to process each new value efficiently.
QUESTION 10:
What is the difference between a stream and a list?
ANSWER:
A list is a collection of elements that we already have access to.
A stream represents values arriving over time.
We process each new value without needing to store the entire stream.
QUESTION 11:
What happens if the heap contains fewer than K elements?
ANSWER:
We insert the new value without removing anything.
The heap gradually grows until it reaches size K.
The kth largest element becomes available once at least K values have been processed.
The standard LeetCode problem guarantees that the kth largest element exists when add() returns its required result.
QUESTION 12:
Why do we use a class instead of a standalone function?
ANSWER:
The class maintains state between operations.
It stores:
1. The value of K.
2. The current Min-Heap.
Every add() operation uses the same stored state.
This is useful for problems involving continuous updates and streaming data.
14. MY LEARNING CHECKLIST
--------------------------------------------------------
[ ] I understand the Kth Largest Element problem.
[ ] I understand what a stream of integers means.
[ ] I understand the difference between kth largest and kth distinct largest.
[ ] I understand what a Min-Heap is.
[ ] I understand why the smallest element is at the root.
[ ] I understand how Python's heapq module works.
[ ] I understand what heapq.heappush() does.
[ ] I understand what heapq.heappop() does.
[ ] I understand why we use heap[0].
[ ] I understand what len() does.
[ ] I understand how __init__() works.
[ ] I understand what self represents.
[ ] I understand how an object maintains its state.
[ ] I understand why we store k in self.k.
[ ] I understand why we create an empty heap.
[ ] I understand why the heap contains at most K elements.
[ ] I understand why we initially insert values.
[ ] I understand why the constructor calls self.add().
[ ] I understand why we check len(heap) < k.
[ ] I understand why we compare val with heap[0].
[ ] I understand why we remove the smallest element.
[ ] I understand why we insert a new larger value.
[ ] I understand why smaller values are ignored.
[ ] I understand why duplicate values are allowed.
[ ] I understand the heap invariant.
[ ] I understand why heap[0] represents the kth largest.
[ ] I understand why add() takes O(log K).
[ ] I understand why initialization takes O(N log K).
[ ] I understand why space complexity is O(K).
[ ] I can explain the solution in an interview.
[ ] I can write this solution without looking.
========================================================
15. TESTING THE SOLUTION
========================================================
"""
# TEST CASES
test_cases = [
    {
        "k": 3,
        "nums": [4, 5, 8, 2],
        "operations": [3, 5, 10, 9, 4],
        "expected": [4, 5, 5, 8, 8]
    },
    {
        "k": 1,
        "nums": [],
        "operations": [-3, -2, -4, 0, 4],
        "expected": [-3, -2, -2, 0, 4]
    }
]
passed = 0
print("KTH LARGEST ELEMENT IN A STREAM - TEST RESULTS")
print("-----------------------------------------------")
for index, test in enumerate(test_cases, start=1):
    # Create a new KthLargest object
    solution = KthLargest(test["k"], test["nums"])
    # Process all new stream values
    results = []
    for val in test["operations"]:
        results.append(solution.add(val))
    # Compare actual results with expected results
    expected = test["expected"]
    print("Test:", index)
    print("K:", test["k"])
    print("Initial numbers:", test["nums"])
    print("Operations:", test["operations"])
    print("Expected:", expected)
    print("Actual:", results)
    if results == expected:
        print("Status: PASS")
        passed += 1
    else:
        print("Status: FAIL")
    print("-----------------------------------------------")
print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")
