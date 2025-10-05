# Оголошення вузла однозв'язного списку
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# 1. Реверсування однозв'язного списку
def reverse_list(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev

# 2. Сортування однозв'язного списку методом злиття
def merge_sort(head):
    if not head or not head.next:
        return head

    # Шукаємо середину списку (алгоритм "повільний-швидкий" вказівник)
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    # Ділимо список на дві частини
    mid = slow.next
    slow.next = None

    left = merge_sort(head)
    right = merge_sort(mid)

    return merge_sorted_lists(left, right)

# 3. Злиття двох відсортованих списків у один (merge)
def merge_sorted_lists(l1, l2):
    dummy = ListNode()
    tail = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 if l1 else l2
    return dummy.next

# --- Додаткові функції для тестування і демонстрації ---
def list_to_linkedlist(lst):
    dummy = ListNode()
    curr = dummy
    for x in lst:
        curr.next = ListNode(x)
        curr = curr.next
    return dummy.next

def linkedlist_to_list(head):
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result

# --- Приклади використання ---
lst1 = list_to_linkedlist([5, 2, 8, 3, 1])
lst2 = list_to_linkedlist([2, 4, 6])

# 1. Реверсування
reversed_lst1 = reverse_list(lst1)
print("Реверсований список:", linkedlist_to_list(reversed_lst1))

# (Для подальших прикладів створюємо списки знову)
lst1 = list_to_linkedlist([5, 2, 8, 3, 1])
lst2 = list_to_linkedlist([2, 4, 6])

# 2. Сортування методом злиття
sorted_lst1 = merge_sort(lst1)
print("Відсортований список lst1:", linkedlist_to_list(sorted_lst1))

# 3. Злиття двох відсортованих списків
# (Обидва списки мають бути відсортовані для коректної роботи)
sorted_lst2 = merge_sort(lst2)
merged = merge_sorted_lists(sorted_lst1, sorted_lst2)
print("Результат злиття:", linkedlist_to_list(merged))
