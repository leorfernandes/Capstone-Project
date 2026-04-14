from heap import MinHeap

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

        for node in self.nodes:
            if node not in visited:
                count += 1
                stack = [node]
                while stack:
                    curr = stack.pop()
                    if curr not in visited:
                        visited.add(curr)
                        neighbors = [v for v, w in self.adj.get(curr, [])]
                        stack.extend(set(neighbors) - visited)
        return count

    def get_summary(self):
                n = len(self.nodes)
                e = sum(len(x) for x in self.adj.values())
                c = self.count_connected_components() 
                return n, e, c

    def get_neighbors(self, node):
        return self.adj.get(node, [])
    
    def find_cycles(self):
        visited = {node: "WHITE" for node in self.nodes}
        cycles = []

        def dfs(u, path):
            visited[u] = "GRAY"
            path.append(u)

            for v, weight in self.adj.get(u, []):
                if visited[v] == "GRAY":
                    cycle_start_index = path.index(v)
                    cycles.append(path[cycle_start_index:].copy())
                elif visited[v] == "WHITE":
                    dfs(v, path)

            path.pop()
            visited[u] = "BLACK"

        for node in self.nodes:
            if visited[node] == "WHITE":
                dfs(node, [])
        
        return cycles
    
    def dijkstra(self, start, end):
        distances = {node: float('inf') for node in self.nodes}
        distances[start] = 0
        predecessors = {node: None for node in self.nodes}
        
        pq = MinHeap()
        pq.enqueue((0, start))

        while not pq.is_empty():
            current_distance, u = pq.dequeue()

            if u == end:
                break

            if current_distance > distances[u]:
                continue

            for v, weight in self.adj.get(u, []):
                distance = current_distance + weight

                if distance < distances[v]:
                    distances[v] = distance
                    predecessors[v] = u
                    pq.enqueue((distance, v))

        path = []
        curr = end
        while curr is not None:
            path.append(curr)
            curr = predecessors[curr]
        path.reverse()

        if distances[end] == float('inf'):
            return [], float('inf')
        return path, distances[end]
    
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