import uuid
import networkx as nx
import matplotlib.pyplot as plt

class Node:
    def __init__(self, key, color="#1296F0"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph

def draw_tree(tree_root):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)
    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}
    plt.figure(figsize=(8, 5))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()

def build_heap_tree(heap, idx=0):
    if idx >= len(heap):
        return None
    node = Node(heap[idx])
    left_idx = 2 * idx + 1
    right_idx = 2 * idx + 2
    node.left = build_heap_tree(heap, left_idx)
    node.right = build_heap_tree(heap, right_idx)
    return node

def get_gradient_colors(n, start_color="#0A2472", end_color="#1296F0"):
    # Returns color gradient from dark (start) to light (end), format: #RRGGBB
    import matplotlib.colors as mcolors
    start = mcolors.hex2color(start_color)
    end = mcolors.hex2color(end_color)
    colors = [mcolors.to_hex([start[j]*(1-i/(n-1)) + end[j]*(i/(n-1)) for j in range(3)]) for i in range(n)]
    return colors

def dfs_traverse(root):
    stack = [root]
    order = []
    visited = set()
    while stack:
        node = stack.pop()
        if node and node.id not in visited:
            order.append(node)
            visited.add(node.id)
            # Right added first for left-to-right DFS
            if node.right: stack.append(node.right)
            if node.left: stack.append(node.left)
    return order

def bfs_traverse(root):
    from collections import deque
    queue = deque([root])
    order = []
    visited = set()
    while queue:
        node = queue.popleft()
        if node and node.id not in visited:
            order.append(node)
            visited.add(node.id)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
    return order

def visualize_traversal(root, order_type="dfs"):
    if order_type == "dfs":
        order_nodes = dfs_traverse(root)
    else:
        order_nodes = bfs_traverse(root)
    colors = get_gradient_colors(len(order_nodes))
    # Присвоїти відтінки вузлам у порядку обходу
    for i, node in enumerate(order_nodes):
        node.color = colors[i]
    draw_tree(root)

# Побудова дерева
heap = [0, 1, 4, 3, 5, 10]
tree_root = build_heap_tree(heap)

# Візуалізувати обхід у глибину (DFS)
visualize_traversal(tree_root, order_type="dfs")

# Візуалізувати обхід у ширину (BFS)
visualize_traversal(tree_root, order_type="bfs")
