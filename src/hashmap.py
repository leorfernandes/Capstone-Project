class CustomHashMap:
    def __init__(self, initial_size=10):
        self.size = initial_size
        self.count = 0
        self.table = [[] for _ in range(self.size)]

    def _hash(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        index = self._hash(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index][i] = (key, value)
                return
        
        self.table[index].append((key, value))
        self.count += 1

        if self.count / self.size > 0.7:
            self._resize()

    def search(self, key):
        index = self._hash(key)
        for k, v in self.table[index]:
            if k == key:
                return v
        return None

    def delete(self, key):
        index = self._hash(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index].pop(i)
                self.count -= 1
                return True
        return False

    def _resize(self):
        old_table = self.table
        self.size *= 2
        self.table = [[] for _ in range(self.size)]
        self.count = 0
        
        for bucket in old_table:
            for k, v in bucket:
                self.insert(k, v)

# Test the CustomHashMap
if __name__ == "__main__":
    # 1. Initialize with a very small size (2) to force a resize quickly
    h = CustomHashMap(initial_size=2)
    
    # 2. Test Basic Insertion
    h.insert("PlaceA", {"location": "CityA", "capacity": 500})
    
    # 3. Test Searching 
    print(f"PlaceA Info: {h.search('PlaceA')}") # Should show {'location': 'CityA', 'capacity': 500}
    
    # 3. Test Updating existing key
    h.insert("PlaceA", {"location": "CityA", "capacity": 550})
    print(f"Updated PlaceA Capacity: {h.search('PlaceA')['capacity']}") # Should be 550
    
    # 4. Test the Resize (Triggering the 0.7 Load Factor)
    h.insert("PlaceB", {"location": "CityB", "capacity": 1000})
    
    # Resize should have occurred here
    print(f"Items in map: {h.count}") # Should be 2
    print(f"New Table Size: {h.size}") # Should be 4
    
    # 5. Verify data is still there after rehash
    print(f"Is PlaceB still there? {h.search('PlaceB') is not None}") # Should be True
    
    # 6. Test Delete
    h.delete("PlaceA")
    print(f"PlaceA after deletion: {h.search('PlaceA')}") # Should be None