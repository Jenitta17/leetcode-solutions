class Solution(object):
    def sortList(self, head):
        values = []
        current = head
        while current is not None:
            values.append(current.val)
            current = current.next
        values.sort()
        current = head
        i = 0
        while current is not None:
            current.val = values[i]
            i = i + 1
            current = current.next
        return head
