def bfs():
    bfs_basic = """
# BFS – Basic Implementation
import queue, time
import networkx as nx
import matplotlib.pyplot as plt

def order_bfs(graph, start_node):
    visited = set()
    q = queue.Queue()
    q.put(start_node)
    order = []
    
    while not q.empty():
        vertex = q.get()
        if vertex not in visited:
            order.append(vertex)
            visited.add(vertex)
            for node in graph[vertex]:
                if node not in visited:
                    q.put(node)
    return order

def visualize_search(G, order, title, pos):
    fig, ax = plt.subplots()
    plt.title(title)
    for i, node in enumerate(order, start=1):
        plt.clf()
        plt.title(title)
        nx.draw(G, pos, with_labels=True,
                node_color=['r' if n == node else 'g' for n in G.nodes])
        plt.draw()
        plt.pause(2)
    plt.show()
    time.sleep(2)

G = nx.Graph()
G.add_edges_from([
    ('A','B'), ('A','C'), ('B','D'), ('B','E'), ('C','F'), ('C','G')
])
pos = nx.spring_layout(G)

bfs_order = order_bfs(G, start_node='A')

visualize_search(G, bfs_order,
                 title="BFS Visualization",
                 pos=pos)
"""
    print(bfs_basic)

# Run to print the first BFS code
bfs()

def bfs_with_path():
    bfs_path = """
# BFS – With Path Tracking and Visualization
import queue, time
import networkx as nx
import matplotlib.pyplot as plt

def order_bfs(graph, start_node, goal_node):
    visited = set()
    parent = {}
    q = queue.Queue()
    q.put(start_node)
    order = []
    
    while not q.empty():
        vertex = q.get()
        if vertex not in visited:
            order.append(vertex)
            visited.add(vertex)
            if vertex == goal_node:
                break
            for node in graph[vertex]:
                if node not in visited:
                    parent[node] = vertex
                    q.put(node)
                    
    # Reconstruct path
    path = []
    if goal_node in visited:
        node = goal_node
        while node != start_node:
            path.append(node)
            node = parent[node]
        path.append(start_node)
        path.reverse()
    return order, path

def visualize_search(G, order, path, title, pos):
    fig, ax = plt.subplots()
    for i, node in enumerate(order, start=1):
        plt.clf()
        plt.title(f"{title}\\nExploring: {node}")
        nx.draw(G, pos, with_labels=True,
                node_color=['r' if n == node else 'g' for n in G.nodes])
        plt.draw()
        plt.pause(1.5)
    plt.clf()
    nx.draw(G, pos, with_labels=True,
            node_color=['y' if n in path else 'g' for n in G.nodes],
            width=2)
    plt.title(f"{title}\\nFinal Path: {' → '.join(path)}")
    plt.show()
    time.sleep(2)

G = nx.Graph()
G.add_edges_from([
    ('A','B'), ('A','C'), ('B','D'), ('B','E'), ('C','F'), ('C','G')
])
pos = nx.spring_layout(G)

bfs_order, bfs_path = order_bfs(G, start_node='A', goal_node='G')
visualize_search(G, bfs_order, bfs_path, "BFS Visualization", pos)
"""
    print(bfs_path)

# Run to print the second BFS code
bfs_with_path()

