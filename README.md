# Smart Network Logistics Engine (SNLE)
## COMP 251: Final Course Capstone > University of the Fraser Valley — Winter 2026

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