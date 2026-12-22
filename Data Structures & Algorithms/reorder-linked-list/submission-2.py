# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        def merge(l1, l2):
            if not l1:
                return l2
            if not l2:
                return l1
            head = l1
            while l1.next and l2:
                node = l2
                l2 = l2.next
                node.next = None
                temp = l1.next
                l1.next = node
                node.next = temp
                l1 = temp
            if l2:
                l1.next = l2

        def reverse_list(head):
            if not head:
                return head
            prev = None
            curr = head
            while curr:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
            return prev
         
        if not head or not head.next:
            return
        list1 = head
        slow = head
        fast = head
        prev = None
        while fast and fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        list2 = slow.next
        slow.next = None
        
        list2 = reverse_list(list2)
        merge(list1,list2)


        