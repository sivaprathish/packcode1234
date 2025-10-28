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


def dfs():
    dfs_basic = """
# DFS – Basic Implementation
import time
import networkx as nx
import matplotlib.pyplot as plt

def order_dfs(graph, start_node):
    visited = set()
    order = []
    stack = [start_node]
    
    while stack:
        vertex = stack.pop()
        if vertex not in visited:
            order.append(vertex)
            visited.add(vertex)
            # Convert neighbors to list before reversing
            neighbors = list(graph[vertex])
            for neighbor in reversed(neighbors):
                if neighbor not in visited:
                    stack.append(neighbor)
    return order

def visualize_search(G, order, title, pos):
    fig, ax = plt.subplots()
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

dfs_order = order_dfs(G, start_node='A')

visualize_search(G, dfs_order,
                 title="DFS Visualization",
                 pos=pos)
"""
    print(dfs_basic)

def dfs_with_path():
    dfs_path = """
# DFS – With Path Tracking and Visualization
import time
import networkx as nx
import matplotlib.pyplot as plt

def order_dfs(graph, start_node, goal_node):
    visited = set()
    parent = {}
    order = []
    stack = [start_node]
    
    while stack:
        vertex = stack.pop()
        if vertex not in visited:
            order.append(vertex)
            visited.add(vertex)
            if vertex == goal_node:
                break
            neighbors = list(graph[vertex])
            for neighbor in reversed(neighbors):
                if neighbor not in visited:
                    parent[neighbor] = vertex
                    stack.append(neighbor)
    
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

dfs_order, dfs_path = order_dfs(G, start_node='A', goal_node='G')
visualize_search(G, dfs_order, dfs_path, "DFS Visualization", pos)
"""
    print(dfs_path)

def ucs():
    ucs_basic = """
# UCS – Basic Implementation
import queue, time
import networkx as nx
import matplotlib.pyplot as plt

def order_ucs(graph, start_node):
    visited = set()
    pq = queue.PriorityQueue()
    pq.put((0, start_node))
    order = []

    while not pq.empty():
        cost, vertex = pq.get() 
        if vertex not in visited:
            visited.add(vertex)
            order.append(vertex)
            for neighbor in graph[vertex]:
                if neighbor not in visited:
                    edge_weight = graph[vertex][neighbor].get('weight', 1)
                    pq.put((cost + edge_weight, neighbor))
    return order

def visualize_search(G, order, title, pos):
    fig, ax = plt.subplots()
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
G.add_weighted_edges_from([
    ('A','B',2), ('A','C',1), ('B','D',4), ('B','E',3),
    ('C','F',5), ('C','G',2)
])
pos = nx.spring_layout(G)

ucs_order = order_ucs(G, start_node='A')

visualize_search(G, ucs_order,
                 title="UCS Visualization",
                 pos=pos)
"""
    print(ucs_basic)

def ucs_with_path():
    ucs_path = """
# UCS – With Path Tracking and Visualization
import queue, time
import networkx as nx
import matplotlib.pyplot as plt

def order_ucs(graph, start_node, goal_node):
    visited = set()
    parent = {}
    pq = queue.PriorityQueue()
    pq.put((0, start_node))
    order = []
    cost_so_far = {start_node: 0}
    
    while not pq.empty():
        cost, vertex = pq.get()
        if vertex in visited:
            continue
        visited.add(vertex)
        order.append(vertex)
        if vertex == goal_node:
            break
        for neighbor in graph[vertex]:
            edge_weight = graph[vertex][neighbor].get('weight', 1)
            new_cost = cost_so_far[vertex] + edge_weight
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                parent[neighbor] = vertex
                pq.put((new_cost, neighbor))
                
    # Reconstruct path
    path = []
    total_cost = None
    if goal_node in visited:
        node = goal_node
        total_cost = cost_so_far[goal_node]
        while node != start_node:
            path.append(node)
            node = parent[node]
        path.append(start_node)
        path.reverse()
    return order, path, total_cost

def visualize_search(G, order, path, total_cost, title, pos):
    fig, ax = plt.subplots()
    edge_labels = nx.get_edge_attributes(G, 'weight')
    
    # Step-by-step exploration
    for i, node in enumerate(order, start=1):
        plt.clf()
        plt.title(f"{title}\\nExploring: {node}")
        nx.draw(G, pos, with_labels=True,
                node_color=['r' if n==node else 'g' for n in G.nodes],
                node_size=800, font_size=10)
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
        plt.draw()
        plt.pause(1.5)

    # Final path highlight
    plt.clf()
    nx.draw(G, pos, with_labels=True,
            node_color=['y' if n in path else 'g' for n in G.nodes],
            node_size=800, font_size=10, width=2)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    
    # Highlight path edges
    path_edges = list(zip(path, path[1:]))
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, width=3, edge_color='r')
    
    plt.title(f"{title}\\nFinal Path: {' → '.join(path)} (Cost = {total_cost})")
    plt.show()
    time.sleep(2)

# Define weighted graph
G = nx.Graph()
G.add_weighted_edges_from([
    ('A','B',2), ('A','C',1), ('B','D',4), ('B','E',3),
    ('C','F',5), ('C','G',2)
])
pos = nx.spring_layout(G, seed=42)

ucs_order, ucs_path, ucs_cost = order_ucs(G, start_node='A', goal_node='G')
visualize_search(G, ucs_order, ucs_path, ucs_cost, "UCS Visualization", pos)
"""
    print(ucs_path)

def agents():
    agents_code = """

import random

class LawnMowerEnvironment:
    def __init__(self, grid, start=(0,0)):
        self.grid = grid 
        self.x, self.y = start
        self.score = 0 

    def get_state(self):
        return self.grid[self.x][self.y]

    def perform_action(self, action):
        if action == "CUT":
            if self.grid[self.x][self.y] == 'G':
                self.grid[self.x][self.y] = 'C'
                self.score += 10
            else:
                self.score -= 5
        elif action.startswith("MOVE_"):
            dx, dy = 0, 0
            if action == "MOVE_N": dx, dy = -1, 0
            elif action == "MOVE_S": dx, dy = 1, 0
            elif action == "MOVE_E": dx, dy = 0, 1
            elif action == "MOVE_W": dx, dy = 0, -1

            new_x, new_y = self.x + dx, self.y + dy
            if 0 <= new_x < len(self.grid) and 0 <= new_y < len(self.grid[0]):
                self.x, self.y = new_x, new_y
                self.score -= 1
            else:
                self.score -= 1 


class SimpleReflexAgent:
    def act(self, percept):
        if percept == 'G':
            return "CUT"
        return random.choice(["MOVE_N", "MOVE_S", "MOVE_E", "MOVE_W"])

class ModelBasedReflexAgent:
    def __init__(self):
        self.model = {}

    def act(self, percept, location):
        self.model[location] = percept
        if percept == 'G':
            return "CUT"
        return random.choice(["MOVE_N", "MOVE_S", "MOVE_E", "MOVE_W"])

class GoalBasedAgent:
    def __init__(self, goal='C'):
        self.goal = goal

    def act(self, percept):
        if percept != self.goal:
            return "CUT"
        return random.choice(["MOVE_N", "MOVE_S", "MOVE_E", "MOVE_W"])

class UtilityBasedAgent:
    def utility(self, state):
        return 10 if state == 'G' else -1

    def act(self, percept):
        if percept == 'G':
            return "CUT"
        return random.choice(["MOVE_N", "MOVE_S", "MOVE_E", "MOVE_W"])

class LearningAgent:
    def __init__(self):
        self.knowledge = {}

    def act(self, percept, location):
        if percept == 'G':
            self.knowledge[location] = 'C'
            return "CUT"
        return random.choice(["MOVE_N", "MOVE_S", "MOVE_E", "MOVE_W"])


def simulate(agent, env, steps=10):
    for step in range(steps):
        percept = env.get_state()
        location = (env.x, env.y)
        if isinstance(agent, (ModelBasedReflexAgent, LearningAgent)):
            action = agent.act(percept, location)
        else:
            action = agent.act(percept)
        env.perform_action(action)
        print(f"Step {step+1}: Loc={location}, Percept={percept}, Action={action}, Score={env.score}")

if __name__ == "__main__":
    grid = [
        ['G', 'G', 'C'],
        ['C', '#', 'G'],
        ['G', 'C', 'G']
    ]
    
    print("\\n--- Simple Reflex Agent ---")
    simulate(SimpleReflexAgent(), LawnMowerEnvironment([row[:] for row in grid]))

    print("\\n--- Model-Based Reflex Agent ---")
    simulate(ModelBasedReflexAgent(), LawnMowerEnvironment([row[:] for row in grid]))

    print("\\n--- Goal-Based Agent ---")
    simulate(GoalBasedAgent(), LawnMowerEnvironment([row[:] for row in grid]))

    print("\\n--- Utility-Based Agent ---")
    simulate(UtilityBasedAgent(), LawnMowerEnvironment([row[:] for row in grid]))

    print("\\n--- Learning Agent ---")
    simulate(LearningAgent(), LawnMowerEnvironment([row[:] for row in grid]))
"""
    print(agents_code)



