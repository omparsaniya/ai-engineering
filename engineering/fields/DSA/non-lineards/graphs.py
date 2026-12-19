# GRAPH IMPLEMENTATION
class Graph:
    def __init__(self):
        self.adjacency_list = {}

    def add_vertex(self, vertex):
        if vertex not in self.adjacency_list:
            self.adjacency_list[vertex] = []

    def add_edge(self, vertex1, vertex2):
        if vertex1 in self.adjacency_list and vertex2 in self.adjacency_list:
            self.adjacency_list[vertex1].append(vertex2)
            self.adjacency_list[vertex2].append(vertex1)

    def print_graph(self):
        for vertex in self.adjacency_list:
            print(vertex, ":", self.adjacency_list[vertex])

# PRIM'S ALGORITHM FOR MINIMUM SPANNING TREE
import heapq

def prims_algorithm(graph, start_vertex):
    mst = []
    visited = set()
    min_heap = [(0, start_vertex, None)]  # (weight, vertex, parent)

    while min_heap and len(visited) < len(graph.adjacency_list):
        weight, vertex, parent = heapq.heappop(min_heap)

        if vertex in visited:
            continue

        visited.add(vertex)
        if parent is not None:
            mst.append((parent, vertex, weight))

        for neighbor in graph.adjacency_list[vertex]:
            if neighbor not in visited:
                edge_weight = get_edge_weight(graph, vertex, neighbor)
                heapq.heappush(min_heap, (edge_weight, neighbor, vertex))

    return mst

def get_edge_weight(graph, vertex1, vertex2):
    # This function should return the weight of the edge between vertex1 and vertex2
    # You would need to implement this based on your graph representation
    pass


# KRUSKAL'S ALGORITHM FOR MINIMUM SPANNING TREE
def kruskals_algorithm(graph):
    edges = []
    for vertex in graph.adjacency_list:
        for neighbor in graph.adjacency_list[vertex]:
            weight = get_edge_weight(graph, vertex, neighbor)
            edges.append((weight, vertex, neighbor))

    edges.sort()  # Sort edges by weight
    parent = {}
    rank = {}

    def find(vertex):
        if parent[vertex] != vertex:
            parent[vertex] = find(parent[vertex])
        return parent[vertex]

    def union(vertex1, vertex2):
        root1 = find(vertex1)
        root2 = find(vertex2)

        if root1 != root2:
            if rank[root1] > rank[root2]:
                parent[root2] = root1
            elif rank[root1] < rank[root2]:
                parent[root1] = root2
            else:
                parent[root2] = root1
                rank[root1] += 1

    for vertex in graph.adjacency_list:
        parent[vertex] = vertex
        rank[vertex] = 0

    mst = []
    for weight, vertex1, vertex2 in edges:
        if find(vertex1) != find(vertex2):
            union(vertex1, vertex2)
            mst.append((vertex1, vertex2, weight))

    return mst


# DIJKSTRA'S ALGORITHM FOR SHORTEST PATH
import heapq

def dijkstras_algorithm(graph, start_vertex):
    distances = {vertex: float('inf') for vertex in graph.adjacency_list}
    distances[start_vertex] = 0
    visited = set()
    min_heap = [(0, start_vertex)]

    while min_heap:
        current_distance, current_vertex = heapq.heappop(min_heap)

        if current_vertex in visited:
            continue

        visited.add(current_vertex)

        for neighbor in graph.adjacency_list[current_vertex]:
            edge_weight = get_edge_weight(graph, current_vertex, neighbor)
            distance = current_distance + edge_weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(min_heap, (distance, neighbor))

    return distances

# BELLMAN-FORD ALGORITHM FOR SHORTEST PATH
def bellman_ford_algorithm(graph, start_vertex):
    distances = {vertex: float('inf') for vertex in graph.adjacency_list}
    distances[start_vertex] = 0

    for _ in range(len(graph.adjacency_list) - 1):
        for vertex in graph.adjacency_list:
            for neighbor in graph.adjacency_list[vertex]:
                edge_weight = get_edge_weight(graph, vertex, neighbor)
                if distances[vertex] + edge_weight < distances[neighbor]:
                    distances[neighbor] = distances[vertex] + edge_weight

    # Check for negative weight cycles
    for vertex in graph.adjacency_list:
        for neighbor in graph.adjacency_list[vertex]:
            edge_weight = get_edge_weight(graph, vertex, neighbor)
            if distances[vertex] + edge_weight < distances[neighbor]:
                raise ValueError("Graph contains a negative weight cycle")

    return distances

# FLOYD-WARSHALL ALGORITHM FOR ALL PAIRS SHORTEST PATH
def floyd_warshall_algorithm(graph):
    vertices = list(graph.adjacency_list.keys())
    num_vertices = len(vertices)
    distances = {vertex: {v: float('inf') for v in vertices} for vertex in vertices}

    for vertex in vertices:
        distances[vertex][vertex] = 0

    for vertex in graph.adjacency_list:
        for neighbor in graph.adjacency_list[vertex]:
            edge_weight = get_edge_weight(graph, vertex, neighbor)
            distances[vertex][neighbor] = edge_weight

    for k in vertices:
        for i in vertices:
            for j in vertices:
                if distances[i][j] > distances[i][k] + distances[k][j]:
                    distances[i][j] = distances[i][k] + distances[k][j]

    return distances

# DEPTH-FIRST SEARCH (DFS) AND BREADTH-FIRST SEARCH (BFS)
def depth_first_search(graph, start_vertex, visited=None):
    if visited is None:
        visited = set()
    visited.add(start_vertex)
    print(start_vertex, end=" ")

    for neighbor in graph.adjacency_list[start_vertex]:
        if neighbor not in visited:
            depth_first_search(graph, neighbor, visited)

def breadth_first_search(graph, start_vertex):
    visited = set()
    queue = [start_vertex]
    visited.add(start_vertex)

    while queue:
        current_vertex = queue.pop(0)
        print(current_vertex, end=" ")

        for neighbor in graph.adjacency_list[current_vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

