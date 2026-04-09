class Graph:
    def __init__(self):
        self.adj = {}
        self.nodes = set()

    def add_node(self, node):
        if node not in self.adj:
            self.adj[node] = []
            self.nodes.add(node)

    def add_edge(self, u, v, weight):
        self.add_node(u)
        self.add_node(v)
        self.adj[u].append((v, weight))

    def count_connected_components(self):
        # Find islands
        visited = set()
        count = 0
        
        undirected = {n: set() for n in self.nodes}
        for u in self.adj:
            for v, w in self.adj[u]:
                undirected[u].add(v)
                undirected[v].add(u)

        for node in self.nodes:
            if node not in visited:
                count += 1
                stack = [node]
                while stack:
                    curr = stack.pop()
                    if curr not in visited:
                        visited.add(curr)
                        # combine sets
                        stack.extend(undirected[curr] - visited)
        return count

    def get_summary(self):
                n = len(self.nodes)
                e = sum(len(x) for x in self.adj.values())
                c = self.count_connected_components() 
                return n, e, c

    def get_neighbors(self, node):
        return self.adj.get(node, [])
    
# Example Testing
if __name__ == "__main__":
    g = Graph()
    
    # Testing Data
    edges_to_add = [
        ("PlaceA", "PlaceB", 4),
        ("PlaceC", "PlaceD", 2),
    ]
    
    for u, v, w in edges_to_add:
        g.add_edge(u, v, w)

    # Summary Test
    nodes, edges, components = g.get_summary()
    
    print(f"Nodes Found: {nodes}")         # Expected: 4
    print(f"Edges Found: {edges}")         # Expected: 2
    print(f"Components: {components}")     # Expected: 2 (Island 1: A-B, Island 2: C-D)
    
    # Neighbors Test
    print(f"PlaceA neighbors: {g.get_neighbors('PlaceA')}") # Expected: [('PlaceB', 4)]
    print(f"PlaceD neighbors: {g.get_neighbors('PlaceD')}") # Expected: [] since it's only a destination