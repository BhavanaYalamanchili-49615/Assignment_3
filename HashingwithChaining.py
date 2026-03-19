"""The implementation generates a hash-table with chaining to deal with collisions with each bucket being a list of key-value pairs. The main 
functions are addition of new objects, searching and locating of values using key and removal of the current one. This is illustrated in the program which uses sample data to show how the table changes after each operation.
"""
# creating hash table using chaining
class HashTable:
    # initializing table with fixed size
    def __init__(self, size=10):
        self.size = size
        # creating empty buckets
        self.table = [[] for _ in range(size)]

    # computing index using hash function
    def hash_function(self, key):
        return hash(key) % self.size

    # inserting key value pair into table
    def insert(self, key, value):
        index = self.hash_function(key)
        # checking for existing key and updating value
        for pair in self.table[index]:
            if pair[0] == key:
                pair[1] = value
                return
        # adding new key value pair
        self.table[index].append([key, value])

    # searching value using key
    def search(self, key):
        index = self.hash_function(key)
        # finding key in bucket
        for pair in self.table[index]:
            if pair[0] == key:
                return pair[1]
        # returning none if not found
        return None

    # deleting key value pair
    def delete(self, key):
        index = self.hash_function(key)
        # finding key and removing pair
        for i, pair in enumerate(self.table[index]):
            if pair[0] == key:
                del self.table[index][i]
                return True
        # returning false if not found
        return False

# running main operations
def main():
    # creating hash table
    ht = HashTable(size=5)

    # inserting elements
    print("Inserting elements:")
    ht.insert("apple", 10)
    ht.insert("banana", 20)
    ht.insert("orange", 30)
    ht.insert("grape", 40)

    # displaying table
    print("\nHash Table:")
    print(ht.table)

    # searching elements
    print("\nSearching elements:")
    print("apple:", ht.search("apple"))
    print("banana:", ht.search("banana"))
    print("cherry not present:", ht.search("cherry"))

    # deleting elements
    print("\nDeleting elements:")
    print("Deleting banana:", ht.delete("banana"))
    print("Deleting cherry:", ht.delete("cherry"))

    # displaying table after deletion
    print("\nHash Table after deletion:")
    print(ht.table)


# running program
if __name__ == "__main__":
    main()