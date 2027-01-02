# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def swapPairs(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        

        dummy = ListNode(0, head)
        prev = dummy
        curr = head

        while curr and curr.next:
            first = curr
            second = curr.next
            next_pair = second.next

            # Swap the pair
            second.next = first
            first.next = next_pair
            prev.next = second

            # Move pointers forward
            prev = first
            curr = next_pair

        return dummy.next
