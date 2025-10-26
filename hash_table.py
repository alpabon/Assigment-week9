class Contact:
    def __init__(self,name, number):
        self.name = name
        self.number = number
    def __str__(self):
        return f"{self.name}: {self.number}"


    
    

class Node:
   def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None
   
   
     # Delete this line when implementing the class

class HashTable:
    def __init__(self, size):
        self.size = size
        self.data = [None] * size
    def hash_function(self, key):
        total = 0
        for char in key:
            total += ord(char)
        return total % self.size

    def insert(self, key, value):
        index= self.hash_function(key)

        current=  self.data[index]

        if self.data[index] is None:
            self.data[index]= Node(key, value)
            return
        
        while current:
            if current.key == key:
                current.value = value
                return
            if current.next is None:
                break
            current = current.next
        current.next = Node(key, value)

    def search(self, key):
        index= self.hash_function(key)
        current= self.data[index]

        while current:
            if current.key == key:
                return current.value
            current= current.next
        return None
    def print_table(self):
        for i in range(self.size):
            current= self.data[i]
            if current is None:
                print(f"Index {i}: Empty")
            else:
                entries= []
                while current:
                    entries.append(f"{current.key}: {current.value}")
                    current= current.next
                print(f"Index {i}: " + " -> ".join(entries))
# Test your hash table implementation here.  

table = HashTable(10)
table.print_table()
'''
Index 0: Empty
Index 1: Empty
Index 2: Empty
Index 3: Empty
Index 4: Empty
Index 5: Empty
Index 6: Empty
Index 7: Empty
Index 8: Empty
Index 9: Empty 
'''
# Add some values
table.insert("John", "909-876-1234")
table.insert("Rebecca", "111-555-0002")
# Print the new table structure 
table.print_table()
'''
Index 0: Empty
Index 1: Empty
Index 2: Empty
Index 3: Empty
Index 4: Empty
Index 5: Empty
Index 6: Empty
Index 7: - Rebecca: 111-555-0002 
Index 8: Empty
Index 9: - John: 909-876-1234 
'''
# Search for a value
contact = table.search("John") 
print("\nSearch result:", contact)  # Search result: John: 909-876-1234 

# Continuation of code from above
# Edge Case #1 - Hash Collisons (assuming these hash to the same index) 
table.insert("Amy", "111-222-3333") 
table.insert("May", "222-333-1111")  # May collide with Amy depending on hash function 
table.print_table()
'''
Index 0: Empty
Index 1: Empty
Index 2: Empty
Index 3: Empty
Index 4: Empty
Index 5: - Amy: 111-222-3333 - May: 222-333-1111 
Index 6: Empty
Index 7: - Rebecca: 111-555-0002 
Index 8: Empty
Index 9: - John: 909-876-1234 
'''
# Edge Case #2 - Duplicate Keys 
table.insert("Rebecca", "999-444-9999")  # Should update Rebecca's number 
table.print_table()
'''
Index 0: Empty
Index 1: Empty
Index 2: Empty
Index 3: Empty
Index 4: Empty
Index 5: - Amy: 111-222-3333 - May: 222-333-1111 
Index 6: Empty
Index 7: - Rebecca: 999-444-9999 
Index 8: Empty
Index 9: - John: 909-876-1234 
'''
# Edge Case #3 - Searching for a value not in the table
print(table.search("Chris")) # None

#Why is a hash table the right structure for fast lookups?
#because in a hast table, the data is stored in a way that allows for quick access using a unique key. when the poeple want to access to a data value, you use its key to lookit up in an index using a hash function. This index points to the location where the data is stored, allowing for a vey fast times, typically O(1) on average.
#How did you handle collisions?
#I handled collisions using chaining. with this approach, each index in the hash table has a linked list to store multiple key pairs value that hash to the same index. when a collision occurs, the new key value pair is added to the linked list at that index. During search operations.
#When might an engineer choose a hash table over a list or tree?
#An engineer might choose a hash table over a list or tree when fast lookups or deletions are required. hash tables provdes an average time of O(1) while list are tipically O(n). Hash tables are more efficient than trees for simple key value pair storage. Trees are suited for ordered data and range queries, while hash tables are better for access scenarios and quick search.
