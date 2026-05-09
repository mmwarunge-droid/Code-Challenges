# Intuition

The best strategy is to compare nodes from both lists and attach the smaller node to the result list

## Approach

Creating a dummy node to simplify building the merged list then use a current pointer to track the end of the new list

### Compare list1.val and List2.val

Attach smaller node to current.next
Move forward in the list where the node was taken
Move current forward
Attach the remaining part directly and finaly returcn 'dummy.next'

#### Complexity

Time complexity:
0(n+m)
n - length of list 1
m - length of list 2

##### Space complexity:

0(1)
We dont create an extra linked list
