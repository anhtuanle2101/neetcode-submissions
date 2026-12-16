class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class MyHashSet:

    def __init__(self):
        self.size = 1000
        self.hash_set = [Node(0)] * self.size
    
    def hash(self, key):
        return key % self.size

    def add(self, key: int) -> None:
        cur = self.hash_set[self.hash(key)]

        while cur.next:
            if cur.next.data == key:
                return
            cur = cur.next
        
        cur.next = Node(key)

    def remove(self, key: int) -> None:
        cur = self.hash_set[self.hash(key)]
        while cur.next:
            if cur.next.data == key:
                cur.next = cur.next.next
                return
            cur = cur.next

    def contains(self, key: int) -> bool:
        cur = self.hash_set[self.hash(key)]

        while cur.next:
            if cur.next.data == key:
                return True
            cur = cur.next
        
        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)