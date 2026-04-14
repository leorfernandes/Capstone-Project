# Smart Network Logistics Engine (SNLE)
## COMP 251: Final Course Capstone -> University of the Fraser Valley — Winter 2026

## Overview
A command-line logistics engine developed for COMP 251 (Data Structure & Algorithms) at UFV. This project demonstrates the practical implementation of custom data structures—including Graphs, Heaps, Hash Maps, and Tries—to solve real-world routing and dispatching problems using Python.

## Installation & Execution
1. Clone the repository.
2. Ensure you have Python 3.x installed.
3. From the root directory (`snle/`), run the following command:
   ```bash
   python src/main.py
    ```

## System Architecture
- **`graph.py`**: Implements an Adjacency List to represent the delivery network. Contains Dijkstra's Algorithm for shortest pathing and DFS for cycle detection.
- **`heap.py`**: Custom implementation of Binary Min-Heaps and Max-Heaps for priority management (no external libraries used).
- **`utils.py`**: Handles file I/O and parsing of `network.txt`.

## Time and Complexity Analysis

|Module|Data Structure|Algorithm|Time Complexity|Space Complexity|
|------|--------------|---------|---------------|----------------|
|graph.py|Adjacency List|Dijkstra's Algorithm|O(ElogV)|O(V+E)|
|graph.py|Graph|DFS (Cycle Detection)|O(V+E)|O(V)|
|heap.py|Binary Max-Heap|Priority Dispatch|O(logN)|O(N)|
|hashmap.py|Custom Hash Map|Open Addressing/Resize|O(1) Average|O(N)|
|trie.py|Prefix Tree (Trie)|Autocomplete|O(L)|O(S)|

- V: Number of Depots (Vertices)
- E: Number of Routes (Edges) 
- L: Length of prefix (Length)
- S: Total characters in all depot names (Size)

## Sample Output
```bash
==========================================
 ===== Smart Network Logistics Engine ===== 
 1. Display Network Summary
 2. Find Shortest Path
 3. Detect Cycles
 4. Dispatch Highest-Priority Package
 5. Search Depot by Name
 6. Autocomplete Depot Name
 7. Exit
==========================================

Select an option (1-7): 2
Enter start depot: DepotA
Enter destination: DepotC
Optimal Route: DepotA -> WarehouseX -> ZoneSouth -> DepotC
Total Distance: 6km

Select an option (1-7): 3

--- Cycle Detection ---
No cycles detected.
```

## Bonus Feature
**Mockup Metadata Generation:** When network.txt lacks detailed depot information, the system dynamically generates mock metadata to ensure the Hash Map remains functional.