def greet():
    code = '''
import queue,time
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
visualize_search(G, bfs_order, title="BFS Visualization", pos=pos)
    '''
    print(code)
