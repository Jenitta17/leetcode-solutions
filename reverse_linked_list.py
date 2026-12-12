class Solution(object):
    def reverseBetween(self, head, left, right):
        values = []
        current = head
        while current is not None:
            values.append(current.val)
            current = current.next
        i = left - 1
        j = right - 1
        while i < j:
            temp = values[i]
            values[i] = values[j]
            values[j] = temp
            i = i + 1
            j = j - 1
        current = head
        k = 0
        while current is not None:
            current.val = values[k]
            k = k + 1
            current = current.next
        return head
