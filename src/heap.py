class Package:
    def __init__(self, package_id, priority, destination, weight_kg):
        self.package_id = package_id
        self.priority = priority
        self.destination = destination
        self.weight_kg = weight_kg

    def __lt__(self, other):
        return self.priority < other.priority

class Heap:
    def __init__(self):
        self.heap = []

    def compare(self, child, parent):
        raise NotImplementedError

    def is_empty(self):
        return len(self.heap) == 0

    def peek(self):
        return self.heap[0] if not self.is_empty() else None

    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def enqueue(self, item):
        self.heap.append(item)
        self._percolate_up(len(self.heap) - 1)

    def dequeue(self):
        if self.is_empty():
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        root = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._percolate_down(0)
        return root

    def _percolate_up(self, index):
        parent = (index - 1) // 2
        if index > 0 and self.compare(self.heap[index], self.heap[parent]):
            self._swap(index, parent)
            self._percolate_up(parent)

    def _percolate_down(self, index):
        target = index
        left = 2 * index + 1
        right = 2 * index + 2

        if left < len(self.heap) and self.compare(self.heap[left], self.heap[target]):
            target = left
        if right < len(self.heap) and self.compare(self.heap[right], self.heap[target]):
            target = right

        if target != index:
            self._swap(index, target)
            self._percolate_down(target)

class MinHeap(Heap):
    def __init__(self):
        super().__init__()

    def compare(self, child, parent):
        return child < parent

class MaxHeap(Heap):
    def __init__(self):
        super().__init__()

    def compare(self, child, parent):
        return child > parent

# Testing the Heap implementation
if __name__ == "__main__":
    pq = MinHeap()
    pq.enqueue(5)
    pq.enqueue(10)
    pq.enqueue(3)
    print("MinHeap:", pq.dequeue()) # Expected 3

    pq = MaxHeap()
    pq.enqueue(5)
    pq.enqueue(10)
    pq.enqueue(3)
    print("MaxHeap:", pq.dequeue()) # Expected 10