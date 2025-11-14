# hash_table.py

class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None

class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, value, allow_update=False):
        index = self.hash_function(key)
        new_node = Node(key, value)

        if self.table[index] is None:
            self.table[index] = new_node
            return True

        current = self.table[index]
        while current:
            if current.key == key:
                if allow_update:
                    current.value = value  # update existing (used in edit)
                    print(f"Product ID '{key}' updated successfully.")
                    return True
                else:
                    print(f"Error: Product ID '{key}' already exists. Insertion skipped.")
                    return False
            if current.next is None:
                break
            current = current.next

        # Add new node at the end
        current.next = new_node
        return True

    def search(self, key):
        index = self.hash_function(key)
        current = self.table[index]
        while current:
            if current.key == key:
                return current.value
            current = current.next
        return None

    def delete(self, key):
        index = self.hash_function(key)
        current = self.table[index]
        prev = None
        while current:
            if current.key == key:
                if prev:
                    prev.next = current.next
                else:
                    self.table[index] = current.next
                return True
            prev = current
            current = current.next
        return False
