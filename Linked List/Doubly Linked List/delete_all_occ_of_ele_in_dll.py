from utils import make_doubly_linked_list, print_dll, DLLNode

def delete_all_occurrences_of_val(head, val):

    temp = head

    while temp:
        if temp.val == val:
            if temp == head:
                head = head.next
                if head:
                    head.prev = None

            else:
                prevptr = temp.prev
                nextptr = temp.next

                if prevptr:
                    prevptr.next = nextptr
                if nextptr:
                    nextptr.prev = prevptr
        temp = temp.next

    return head

## Delete First Occurences of target in DLL
def delete_first_occurrences_of_val(head, val):

    temp = head

    while temp:
        if temp.val == val:
            if temp == head:
                head = head.next
                if head:
                    head.prev = None

            else:
                prevptr = temp.prev
                nextptr = temp.next

                if prevptr:
                    prevptr.next = nextptr
                if nextptr:
                    nextptr.prev = prevptr
            return head
        temp = temp.next



if __name__ == "__main__":

    head = DLLNode(50)

    head.next = DLLNode(50)
    head.next.prev = head

    head.next.next = DLLNode(50)
    head.next.next.prev = head.next

    head.next.next.next = DLLNode(50)
    head.next.next.next.prev = head.next.next

    head.next.next.next.next = DLLNode(50)
    head.next.next.next.next.prev = head.next.next.next

    head.next.next.next.next.next = DLLNode(50)
    head.next.next.next.next.next.prev = head.next.next.next.next

    head.next.next.next.next.next.next = DLLNode(50)
    head.next.next.next.next.next.next.prev = head.next.next.next.next.next

    print_dll(head)

    val = 50
    print("Node to be deleted : ", val)

    head = delete_first_occurrences_of_val(head, val)

    print_dll(head)

