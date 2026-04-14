class TrieNode:
    def __init__(self):
        self.children = {} 
        self.is_end_of_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def autocomplete(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return [] 
            node = node.children[char]
        
        results = []
        self._dfs(node, prefix, results)
        return results

    def _dfs(self, node, current_prefix, results):
        if node.is_end_of_word:
            results.append(current_prefix)
        
        # Sort children keys
        for char in sorted(node.children.keys()):
            self._dfs(node.children[char], current_prefix + char, results)

if __name__ == "__main__":
    t = Trie()
    # Add places
    t.insert("PlaceA")
    t.insert("PlaceB")
    t.insert("DeepStorage")

    # Test 1: Full prefix
    print(f"Prefix 'Pla': {t.autocomplete('Pla')}") # Expect: ['PlaceA', 'PlaceB']

    # Test 2: Shared root
    print(f"Prefix 'Dee': {t.autocomplete('Dee')}") # Expect: ['DeepStorage']

    # Test 3: No match
    print(f"Prefix 'X': {t.autocomplete('X')}") # Expect: []