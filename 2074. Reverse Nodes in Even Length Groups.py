from linkedlistfunc import createNode , LinkedListPrint

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseEvenLengthGroups(self, head: ListNode | None) -> ListNode | None:

        curr = head
        count = 1
        splitValues = []
        chank = []

        while curr:
            chank.append(curr.val)
            if count == len(chank):
                if count % 2 == 0:
                    chank  = chank[::-1]

                splitValues.extend(chank)
                chank = []
                count +=1
            curr = curr.next

        if chank:
            if len(chank) % 2 == 0:
                splitValues.extend(chank[::-1])
            else:
                splitValues.extend(chank)


        temp = head
        for i in splitValues:
            temp.val = i
            temp =  temp.next

        return head

head = [5,2,6,3,9,1,7,3,8,4]
# head = [1,1,0,6]
head = [1,1,0,6,5]

head =  createNode(head)

obj = Solution().reverseEvenLengthGroups(head)

print(obj)
LinkedListPrint(obj)