# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def nextLargerNodes(self, head: ListNode | None) -> list[int]:
        n = 0
        node = head
        arr = []
        while node is not None:
            n += 1
            arr.append(node.val)
            node = node.next
        
        answer = [0] * n
        stack = []

        for i, x in enumerate(arr):
            while stack and x > arr[stack[-1]]:
                j = stack.pop()
                answer[j] = x
            stack.append(i)
        return answer