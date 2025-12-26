# class Solution:
#     def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
#         if not list1: return list2
#         if not list2: return list1
        
#         # Compare and merge recursively
#         if list1.val < list2.val:
#             list1.next = self.mergeTwoLists(list1.next, list2)
#             return list1
#         else:
#             list2.next = self.mergeTwoLists(list1, list2.next)
#             return list2

# ob=Solution()
# ob.mergeTwoLists()


from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2
        if not list2:
            return list1
        
        if list1.val < list2.val:
            list1.next = self.mergeTwoLists(list1.next, list2)
            return list1
        else:
            list2.next = self.mergeTwoLists(list1, list2.next)
            return list2


# ---------- TEMPORARY LISTS BANANA ----------

# list1 = [1, 3, 5]
list1 = ListNode(1)
list1.next = ListNode(3)
list1.next.next = ListNode(5)

# list2 = [2, 4, 6]
list2 = ListNode(2)
list2.next = ListNode(4)
list2.next.next = ListNode(6)


# ---------- FUNCTION CALL ----------
sol = Solution()
merged = sol.mergeTwoLists(list1, list2)


# ---------- OUTPUT PRINT KARNA ----------
while merged:
    print(merged.val, end=" -> ")
    merged = merged.next
print("None")
