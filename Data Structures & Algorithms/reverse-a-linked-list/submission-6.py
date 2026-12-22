# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def reverse_list(prev, head):
            if not head:
                return head
            temp_head = head.next
            head.next = prev
            new_head = head
            if temp_head:
                new_head = reverse_list(head, temp_head)
            return new_head
        return reverse_list(None, head)