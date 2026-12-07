# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:

        a = []
        b = []

        while l1:
            a.append(l1.val)
            l1 = l1.next

        while l2:
            b.append(l2.val)
            l2 = l2.next

        a = a[::-1]
        b = b[::-1]

        num1 = int("".join(map(str, a)))
        num2 = int("".join(map(str, b)))

        total = num1 + num2

        result = list(map(int, str(total)))
        result = result[::-1]

        dummy = ListNode(0)
        current = dummy

        for i in result:
            current.next = ListNode(i)
            current = current.next

        return dummy.next
