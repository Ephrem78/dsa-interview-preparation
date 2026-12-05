
"""
========================================================
PROBLEM: FIND THE DUPLICATE NUMBER
TOPIC: ARRAY / LINKED LIST CYCLE DETECTION
APPROACH: FLOYD'S CYCLE DETECTION (SLOW AND FAST POINTERS)
========================================================
1. PROBLEM DESCRIPTION
--------------------------------------------------------
Given an array called nums containing n + 1 integers:
Every integer is between 1 and n, inclusive.
Only one distinct number is repeated.
Return the repeated number.
IMPORTANT RULES:
1. Do not modify the original nums array.
2. Use only constant extra space: O(1).
3. Do not use a set, dictionary, or another array.
2. EXAMPLE INPUT AND OUTPUT
--------------------------------------------------------
Example 1:
Input:
nums = [1, 3, 4, 2, 2]
Output:
2
Explanation:
The number 2 appears more than once.
Example 2:
Input:
nums = [3, 1, 3, 4, 2]
Output:
3
Explanation:
The number 3 is repeated.
Example 3:
Input:
nums = [3, 3, 3, 3, 3]
Output:
3
Explanation:
The only distinct number in the array is 3, and it is repeated.
3. MY APPROACH: FLOYD'S CYCLE DETECTION
--------------------------------------------------------
We treat the array like a linked list.
Each array value tells us the index of the next position.
For example:
nums = [1, 3, 4, 2, 2]
The connections are:
Index 0 -> Index 1
Index 1 -> Index 3
Index 3 -> Index 2
Index 2 -> Index 4
Index 4 -> Index 2
The connection from index 4 back to index 2 creates a cycle.
The duplicate number is the entrance to that cycle.
We use two pointers:
slow moves one step at a time.
fast moves two steps at a time.
PHASE 1: FIND THE INTERSECTION
1. Initialize slow and fast.
2. Move slow one step.
3. Move fast two steps.
4. Continue until both pointers meet.
PHASE 2: FIND THE CYCLE ENTRANCE
1. Move slow back to index 0.
2. Keep fast at the intersection point.
3. Move both pointers one step at a time.
4. When they meet again, that position is the duplicate number.
4. PYTHON SOLUTION
--------------------------------------------------------
"""
class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        slow = nums[0]
        fast = nums[nums[0]]
        while slow != fast:
            slow = nums[slow]
            fast = nums[nums[fast]]
        slow = 0
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        return slow
"""
5. EXPLANATION OF IMPORTANT LINES
--------------------------------------------------------
class Solution:
Creates a class called Solution.
LeetCode commonly uses this class structure.
def findDuplicate(self, nums: list[int]) -> int:
Defines the function that finds and returns the duplicate number.
self:
Refers to the current Solution object.
nums:
The input array.
list[int]:
Means nums is a list of integers.
-> int:
Means the function returns an integer.
A. UNDERSTAND THE ARRAY AS A LINKED LIST
--------------------------------------------------------
Before understanding the pointers, we must understand one important idea.
We can treat every array index as a node.
The value stored at that index tells us which index comes next.
Example:
nums = [1, 3, 4, 2, 2]
The array is:
Index:  0  1  2  3  4
Value:  1  3  4  2  2
The connections are:
0 -> nums[0] -> 1
1 -> nums[1] -> 3
3 -> nums[3] -> 2
2 -> nums[2] -> 4
4 -> nums[4] -> 2
Therefore:
0 -> 1 -> 3 -> 2 -> 4
              ^       |
              |_______|
We have a cycle because index 4 points back to index 2.
IMPORTANT:
An array index represents the current node.
The value at that index represents the next node.
This is how we turn the array into a linked-list-like structure without creating actual linked-list nodes.
B. INITIALIZE THE SLOW POINTER
--------------------------------------------------------
slow = nums[0]
This starts slow at the index represented by the value at index 0.
Example:
nums = [1, 3, 4, 2, 2]
nums[0] = 1
Therefore:
slow = 1
Remember:
We are following the array connections.
We are not simply moving through neighboring array positions.
C. INITIALIZE THE FAST POINTER
--------------------------------------------------------
fast = nums[nums[0]]
This moves fast two steps from index 0.
Let's understand it in two operations.
FIRST:
nums[0] = 1
The first step takes us to index 1.
SECOND:
nums[1] = 3
The second step takes us to index 3.
Therefore:
fast = 3
Initial state:
slow = 1
fast = 3
WHY DOES FAST MOVE TWO STEPS?
Because Floyd's algorithm compares two runners:
Slow moves one connection at a time.
Fast moves two connections at a time.
If there is a cycle, fast eventually catches slow.
D. FIRST WHILE LOOP: FIND THE INTERSECTION
--------------------------------------------------------
while slow != fast:
This loop continues while slow and fast are at different indices.
!= means not equal.
If the pointers are not equal, they have not met yet.
We continue moving them.
If they are equal, they have reached the same index.
That is the intersection point inside the cycle.
E. MOVE THE SLOW POINTER
--------------------------------------------------------
slow = nums[slow]
Moves slow forward by one connection.
Example:
slow = 1
nums[1] = 3
Therefore:
slow = 3
IMPORTANT:
We do not write slow += 1.
We follow the connection stored in the array.
F. MOVE THE FAST POINTER
--------------------------------------------------------
fast = nums[nums[fast]]
This moves fast forward by two connections.
Let's understand it step by step.
FIRST:
nums[fast]
Finds the next index.
SECOND:
nums[nums[fast]]
Finds the index after that.
Example:
fast = 3
nums[3] = 2
nums[2] = 4
Therefore:
fast = 4
Fast has moved two connections.
G. FIRST PHASE ENDS WHEN THE POINTERS MEET
--------------------------------------------------------
while slow != fast:
    slow = nums[slow]
    fast = nums[nums[fast]]
When slow and fast become equal, the loop stops.
This means both pointers have reached the same index inside the cycle.
IMPORTANT:
This meeting point is not necessarily the duplicate number.
It is only the intersection point.
We still need the second phase to find the cycle entrance.
H. RESET SLOW TO INDEX ZERO
--------------------------------------------------------
slow = 0
Moves slow back to the beginning of the index connections.
Why index 0?
Because the array has n + 1 positions, but every value points to an index from 1 through n.
Index 0 is the starting position outside the cycle.
The cycle entrance is the duplicate number.
We now have:
slow = 0
fast = intersection point
I. SECOND WHILE LOOP: FIND THE CYCLE ENTRANCE
--------------------------------------------------------
while slow != fast:
This loop continues until the two pointers reach the same index again.
This time, both pointers move one step at a time.
Why?
The distance from index 0 to the cycle entrance is equal to the distance from the first intersection point to the cycle entrance when moving around the cycle.
Therefore, moving both pointers one step at a time makes them meet at the cycle entrance.
J. MOVE BOTH POINTERS ONE STEP
--------------------------------------------------------
slow = nums[slow]
Moves slow one connection forward.
fast = nums[fast]
Moves fast one connection forward.
Unlike the first phase, fast does not move two steps here.
Both pointers move at the same speed.
When they meet, they have reached the cycle entrance.
K. RETURN THE DUPLICATE NUMBER
--------------------------------------------------------
return slow
At this point:
slow == fast
Both pointers are at the cycle entrance.
The cycle entrance is the repeated number.
Therefore, return slow.
6. COMPLETE DRY RUN: PHASE 1
--------------------------------------------------------
Input:
nums = [1, 3, 4, 2, 2]
Index:
  0  1  2  3  4
Value:
  1  3  4  2  2
INITIAL STATE:
slow = nums[0]
slow = 1
fast = nums[nums[0]]
fast = nums[1]
fast = 3
Initial:
slow = 1
fast = 3
ITERATION 1:
slow = nums[1] = 3
fast = nums[nums[3]]
fast = nums[2]
fast = 4
Result:
slow = 3
fast = 4
They are not equal.
ITERATION 2:
slow = nums[3] = 2
fast = nums[nums[4]]
fast = nums[2]
fast = 4
Result:
slow = 2
fast = 4
They are not equal.
ITERATION 3:
slow = nums[2] = 4
fast = nums[nums[4]]
fast = nums[2]
fast = 4
Result:
slow = 4
fast = 4
THE POINTERS HAVE MET.
Phase 1 is complete.
IMPORTANT:
The intersection point is index 4.
But the duplicate number is 2.
We must continue to Phase 2.
7. COMPLETE DRY RUN: PHASE 2
--------------------------------------------------------
Before Phase 2:
slow = 0
fast = 4
ITERATION 1:
slow = nums[0] = 1
fast = nums[4] = 2
Result:
slow = 1
fast = 2
They are not equal.
ITERATION 2:
slow = nums[1] = 3
fast = nums[2] = 4
Result:
slow = 3
fast = 4
They are not equal.
ITERATION 3:
slow = nums[3] = 2
fast = nums[4] = 2
Result:
slow = 2
fast = 2
THE POINTERS HAVE MET AGAIN.
The cycle entrance is index 2.
The value returned is:
2
FINAL RESULT:
return 2
The duplicate number is 2.
8. WHY THIS ALGORITHM WORKS
--------------------------------------------------------
The array creates a sequence of connections.
Because every value is between 1 and n, every connection points to a valid array index.
There are n + 1 positions but only n possible destination indices.
Following the connections must eventually repeat an index.
That creates a cycle.
The repeated number identifies the entrance to this cycle.
PHASE 1:
Fast moves twice as quickly as slow.
Inside the cycle, fast eventually catches slow.
PHASE 2:
Slow returns to index 0.
Fast stays at the intersection.
Both move one step at a time.
They meet at the cycle entrance.
That entrance identifies the duplicate number.
9. TIME COMPLEXITY
--------------------------------------------------------
O(N)
Where:
N = Number of elements in nums.
There are two phases.
PHASE 1:
The slow and fast pointers move until they meet inside the cycle.
The number of movements is proportional to N.
PHASE 2:
The pointers move until they meet at the cycle entrance.
The number of movements is also proportional to N.
Each pointer movement performs one or two array lookups.
Array indexing takes O(1) time.
The two phases together take linear time.
Therefore:
TIME COMPLEXITY = O(N)
IMPORTANT:
We do not use a nested loop that checks every pair of elements.
We only follow the connections using two pointers.
10. SPACE COMPLEXITY
--------------------------------------------------------
O(1) — CONSTANT EXTRA SPACE.
We use only two main pointer variables:
slow
fast
We do not create:
1. Another array.
2. A set.
3. A dictionary.
4. A linked list.
5. A collection of visited indices.
The pointers store only individual integer values.
Their memory usage does not grow when the input array becomes larger.
Therefore:
SPACE COMPLEXITY = O(1)
IMPORTANT:
The original nums array is not modified.
11. EDGE CASES
--------------------------------------------------------
EDGE CASE 1: TWO ELEMENTS
Input:
nums = [1, 1]
Expected:
1
EDGE CASE 2: DUPLICATE AT THE BEGINNING
Input:
nums = [1, 1, 2]
Expected:
1
EDGE CASE 3: DUPLICATE AT THE END
Input:
nums = [1, 2, 3, 3]
Expected:
3
EDGE CASE 4: DUPLICATE IN THE MIDDLE
Input:
nums = [1, 3, 4, 2, 2]
Expected:
2
EDGE CASE 5: DUPLICATE NUMBER IS THREE
Input:
nums = [3, 1, 3, 4, 2]
Expected:
3
EDGE CASE 6: ALL VALUES ARE THE SAME
Input:
nums = [3, 3, 3, 3, 3]
Expected:
3
EDGE CASE 7: LARGER ARRAY
Input:
nums = [2, 5, 9, 6, 9, 3, 8, 9, 7, 1]
Expected:
9
EDGE CASE 8: DUPLICATE APPEARS MORE THAN TWICE
Input:
nums = [2, 2, 2, 2, 3]
Expected:
2
12. MY OWN TEST CASES
--------------------------------------------------------
Test 1:
nums = [1, 3, 4, 2, 2]
Expected: 2
Test 2:
nums = [3, 1, 3, 4, 2]
Expected: 3
Test 3:
nums = [1, 1]
Expected: 1
Test 4:
nums = [1, 1, 2]
Expected: 1
Test 5:
nums = [1, 2, 3, 3]
Expected: 3
Test 6:
nums = [3, 3, 3, 3, 3]
Expected: 3
Test 7:
nums = [2, 5, 9, 6, 9, 3, 8, 9, 7, 1]
Expected: 9
Test 8:
nums = [2, 2, 2, 2, 3]
Expected: 2
Test 9:
nums = [1, 4, 4, 2, 3]
Expected: 4
Test 10:
nums = [4, 1, 4, 2, 3]
Expected: 4
========================================================
MY LEARNING CHECKLIST
========================================================
[ ] I understand the Find the Duplicate Number problem.
[ ] I understand the n + 1 array size.
[ ] I understand why values are between 1 and n.
[ ] I understand why we must not modify nums.
[ ] I understand what constant extra space means.
[ ] I understand how an array can represent linked-list connections.
[ ] I understand why an index represents the current node.
[ ] I understand why nums[index] gives the next node.
[ ] I understand why a cycle must exist.
[ ] I understand what slow and fast pointers do.
[ ] I understand why slow starts at nums[0].
[ ] I understand why fast starts at nums[nums[0]].
[ ] I understand slow = nums[slow].
[ ] I understand fast = nums[nums[fast]].
[ ] I understand why Phase 1 finds an intersection.
[ ] I understand why the intersection is not necessarily the duplicate.
[ ] I understand why slow resets to index 0.
[ ] I understand why both pointers move one step in Phase 2.
[ ] I understand why their second meeting is the cycle entrance.
[ ] I understand why the cycle entrance identifies the duplicate.
[ ] I understand why time complexity is O(N).
[ ] I understand why space complexity is O(1).
[ ] I can dry-run both phases without looking.
[ ] I can write the solution without looking.
========================================================
"""
def run_tests():
    solution = Solution()
    test_cases = [
        ([1, 3, 4, 2, 2], 2),
        ([3, 1, 3, 4, 2], 3),
        ([1, 1], 1),
        ([1, 1, 2], 1),
        ([1, 2, 3, 3], 3),
        ([3, 3, 3, 3, 3], 3),
        ([2, 5, 9, 6, 9, 3, 8, 9, 7, 1], 9),
        ([2, 2, 2, 2, 3], 2),
        ([1, 4, 4, 2, 3], 4),
        ([4, 1, 4, 2, 3], 4)
    ]
    passed = 0
    print("FIND THE DUPLICATE NUMBER - TEST RESULTS")
    print("----------------------------------------")
    for nums, expected in test_cases:
        original = nums.copy()
        result = solution.findDuplicate(nums)
        unchanged = nums == original
        status = "PASS" if result == expected and unchanged else "FAIL"
        if status == "PASS":
            passed += 1
        print("Input:", original)
        print("Expected:", expected)
        print("Actual:", result)
        print("Array unchanged:", unchanged)
        print("Status:", status)
        print("----------------------------------------")
    print("FINAL RESULT:", passed, "/", len(test_cases), "TESTS PASSED")
if __name__ == "__main__":
    run_tests()
