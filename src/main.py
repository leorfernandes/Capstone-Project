from graph import Graph
from heap import MaxHeap, MinHeap, Package
from hashmap import CustomHashMap
from trie import Trie
from utils import LoadData

def initialize(file_path):
    graph = Graph()
    depot_metadata = CustomHashMap()
    trie = Trie()
    max_heap = MaxHeap()
    min_heap = MinHeap()
    nodes, edges, packages = LoadData.load_data(file_path)

    for start, end, weight in edges:
        graph.add_edge(start, end, weight)
        trie.insert(start)
        trie.insert(end)
    
    for pkg in packages:
        package = Package(pkg["id"], pkg["priority"], pkg["dest"], pkg["weight"])
        max_heap.enqueue(package)
        min_heap.enqueue(package)

    for node_name in nodes:
        # Check if node_name is a string (only name provided) or a dict (metadata was provided)
        if isinstance(node_name, str):
            # MOCKUP DATA
            metadata = {
                "location": f"{node_name[:1]} Street (Mockup)",
                "capacity": "5000kg (Mockup)",
                "status": "Active (Mockup)"
            }
            depot_metadata.insert(node_name, metadata)
        else:
            depot_metadata.insert(node_name['name'], node_name['metadata'])

    return graph, nodes, trie, max_heap, min_heap, edges, packages, depot_metadata

def main():
    graph, nodes, trie, max_heap, min_heap, edges, packages, depot_metadata = initialize("data/network.txt")

    print("\n" + "="*42)
    print(" ===== Smart Network Logistics Engine ===== ")
    print(" 1. Display Network Summary")
    print(" 2. Find Shortest Path")
    print(" 3. Detect Cycles")
    print(" 4. Dispatch Highest-Priority Package")
    print(" 5. Search Depot by Name")
    print(" 6. Autocomplete Depot Name")
    print(" 7. Exit")
    print("="*42)
        
    while True:
        choice = input("\nSelect an option (1-7): ")

        if choice == '1':
            print("\n=== Network Summary ===")
            nodes, edges, components = graph.get_summary()
            print(f"Total Depots (Nodes): {nodes}")
            print(f"Total Routes (Edges): {edges}")
            print(f"Connected Regions: {components}")

        elif choice == '2':
            start = input("Enter start depot: ")
            end = input("Enter destination: ")

            path, dist = graph.dijkstra(start, end)

            if path:
                print(f"Optimal Route: {' -> '.join(path)}")
                print(f"Total Distance: {dist}km")
            else:
                print("No path found between those depots.")

        elif choice == '3':
            print("\n--- Cycle Detection ---")
            cycles = graph.find_cycles()
            if cycles:
                print(f"Cycles Detected ({len(cycles)}):")
                for i, cycle in enumerate(cycles, 1):
                    print(f"  Cycle {i}: {' -> '.join(cycle)} -> {cycle[0]}")
            else:
                print("No cycles detected.")

        elif choice == '4':
            dispatched = max_heap.dequeue()

            if dispatched is None:
                print("No packages to dispatch.")
                continue
            else:
                print(f"Dispatching: {dispatched.package_id}")
                print(f"Destination: {dispatched.destination}")
                print(f"Priority Level: {dispatched.priority}")

        elif choice == '5':
            name = input("Enter exact Depot Name: ")
            result = depot_metadata.search(name)

            if result:
                print(f"\n--- Data for {name} ---")
                for key, val in result.items():
                    print(f"{key.capitalize()}: {val}")
            else:
                print("Depot not found in database.")

        elif choice == '6':
            prefix = input("Enter depot name prefix: ")
            results = trie.autocomplete(prefix)
            if results:
                print(f"Matching Depots: {', '.join(results)}")
            else:
                print("No depots match that prefix.")

        elif choice == '7':
            print("Shutting down.")
            break

        else:
            print("Invalid selection. Please choose 1-7.")
            
if __name__ == "__main__":
    main()