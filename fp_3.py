import heapq

def dijkstra(graph, start):
    distances = {v: float('inf') for v in graph}
    distances[start] = 0
    visited = set()
    heap = [(0, start)]  # (distance, vertex)

    while heap:
        curr_dist, u = heapq.heappop(heap)
        if u in visited:
            continue
        visited.add(u)
        for v, weight in graph[u]:
            if v not in visited:
                new_dist = curr_dist + weight
                if new_dist < distances[v]:
                    distances[v] = new_dist
                    heapq.heappush(heap, (new_dist, v))
    return distances

# Приклад графа
example_graph = {
    'a': [('b', 1), ('d', 4)],
    'b': [('a', 1), ('c', 2), ('e', 3)],
    'c': [('b', 2)],
    'd': [('a', 4), ('e', 4)],
    'e': [('b', 3), ('d', 4)]
}

# Пошук найкоротших шляхів від 'a'
dijkstra_results = dijkstra(example_graph, 'a')
print(dijkstra_results)
