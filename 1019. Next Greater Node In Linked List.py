from linkedlistfunc import createNode , LinkedListPrint

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def nextLargerNodes(self, head: ListNode | None) -> list[int]:

        values = []
        curr = head

        while curr:
            values.append(curr.val)
            curr = curr.next

        answer = [0] * len(values)
        stack = []

        for i in range(len(values)):
            while stack and values[stack[-1]] < values[i]:

                index = stack.pop()
                answer[index] = values[i]

            stack.append(i)

        return answer


head = [2,7,4,3,5]
# head = [2,1,5]
head = createNode(head)

obj = Solution().nextLargerNodes(head)
print(obj)


