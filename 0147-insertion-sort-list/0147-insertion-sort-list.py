# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertionSortList(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head

        dummy = ListNode(0, head)
        last_sorted = head
        curr = head.next

        while curr:
            if curr.val >= last_sorted.val:
                # Already in sorted order
                last_sorted = last_sorted.next
            else:
                # Find where to insert curr starting from the front
                prev = dummy
                while prev.next.val <= curr.val:
                    prev = prev.next

                # Unlink curr and insert it after prev
                last_sorted.next = curr.next
                curr.next = prev.next
                prev.next = curr

            curr = last_sorted.next

        return dummy.next