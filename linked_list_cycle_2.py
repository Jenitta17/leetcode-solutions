class Solution(object):
    def detectCycle(self, head):
        seen = set()
        current = head
        while current is not None:
            if current in seen:
                return current
            seen.add(current)
            current = current.next
        return None
