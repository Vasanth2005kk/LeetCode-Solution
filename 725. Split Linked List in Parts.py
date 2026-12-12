from linkedlistfunc import createNode , LinkedListPrint
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def splitListToParts(self, head: ListNode | None, k: int) -> list[ListNode | None]:

        total = 0
        curr = head

        while curr:
            total += 1
            curr = curr.next

        quotient = total // k
        remainder = total % k

        sizes = []
        temp = head

        for i in range(k):
            if i < remainder:
                count = quotient + 1
            else:
                count = quotient
            if count == 0:
                sizes.append(None)
                continue

            part_head = temp

            for _ in range(count):
                prev = temp
                temp = temp.next

            prev.next = None

            sizes.append(part_head)

        return sizes



head = [1,2,3,4,5,6,7,8,9,10]
k = 3

head = createNode(head)

obj = Solution().splitListToParts(head,k)
print(obj)