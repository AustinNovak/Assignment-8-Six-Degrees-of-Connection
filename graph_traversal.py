"""
Graph traversal algorithms: BFS and DFS implementations.
Includes testing and benchmarking utilities for social network analysis.
"""

import json
import time
import random
import sys
from pathlib import Path
from collections import deque

# ============================================================================
# PART 1: BREADTH-FIRST SEARCH (BFS)
# ============================================================================

def bfs(graph, start, target):
    """
    Find shortest path between two users using breadth-first search.
    """
    visited = set([start])
    queue = deque([(start, [start])])

    while queue:
        current, path = queue.popleft()

        if current == target:
            return path

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return []


# ============================================================================
# PART 2: DEPTH-FIRST SEARCH (DFS)
# ============================================================================

def dfs(graph, start):
    """
    Find all users reachable from a starting user using depth-first search.
    """
    visited = set()
    stack = [start]

    while stack:
        node = stack.pop()

        if node not in visited:
            visited.add(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    stack.append(neighbor)

    return visited


# ============================================================================
# TESTING AND BENCHMARKING UTILITIES
# ============================================================================

def load_network(size):
    filename = f'data/network_{size}.json'
    if not Path(filename).exists():
        print(f"Error: {filename} not found. Run network_generator.py first.")
        sys.exit(1)

    with open(filename, 'r') as f:
        data = json.load(f)

    graph = {int(k): v for k, v in data['graph'].items()}
    return graph, data['num_users']


def test_bfs():
    print("\n" + "="*70)
    print("TESTING: Breadth-First Search (BFS)")
    print("="*70)

    graph, num_users = load_network(100)

    for i in range(5):
        start = random.randint(0, num_users - 1)
        target = random.randint(0, num_users - 1)

        path = bfs(graph, start, target)

        if path:
            print(f"Test {i+1}: {start} → {target}")
            print(f"  Length: {len(path) - 1}")
            print(f"  Path: {path[:5]}{'...' if len(path) > 5 else ''}")
        else:
            print(f"Test {i+1}: No path")


def test_dfs():
    print("\n" + "="*70)
    print("TESTING: Depth-First Search (DFS)")
    print("="*70)

    graph, num_users = load_network(100)

    for i in range(5):
        start = random.randint(0, num_users - 1)
        reachable = dfs(graph, start)

        print(f"Test {i+1}: Start {start}")
        print(f"  Reachable: {len(reachable)} users")


def benchmark_bfs(graph, num_users, num_trials=10):
    total_time = 0

    for _ in range(num_trials):
        start = random.randint(0, num_users - 1)
        target = random.randint(0, num_users - 1)

        start_time = time.time()
        bfs(graph, start, target)
        total_time += time.time() - start_time

    return total_time / num_trials


def benchmark_dfs(graph, num_users, num_trials=10):
    total_time = 0

    for _ in range(num_trials):
        start = random.randint(0, num_users - 1)

        start_time = time.time()
        dfs(graph, start)
        total_time += time.time() - start_time

    return total_time / num_trials


def run_benchmarks():
    print("\n" + "="*70)
    print("BENCHMARKING: BFS vs DFS")
    print("="*70)

    sizes = [100, 500, 1000]

    for size in sizes:
        graph, num_users = load_network(size)

        bfs_time = benchmark_bfs(graph, num_users)
        dfs_time = benchmark_dfs(graph, num_users)

        print(f"\nSize: {size}")
        print(f"  BFS: {bfs_time*1000:.3f} ms")
        print(f"  DFS: {dfs_time*1000:.3f} ms")


def main():
    if len(sys.argv) < 2:
        return

    option = sys.argv[1]

    if option == '--test-bfs':
        test_bfs()
    elif option == '--test-dfs':
        test_dfs()
    elif option == '--benchmark':
        run_benchmarks()


if __name__ == '__main__':
    main()