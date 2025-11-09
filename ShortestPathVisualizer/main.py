import tkinter as tk
from tkinter import messagebox, simpledialog
import networkx as nx
import matplotlib.pyplot as plt

class ShortestPathApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Shortest Path Spotlight")
        self.graph = nx.DiGraph()

        tk.Button(root, text="Add Node", width=20, command=self.add_node).pack(pady=5)
        tk.Button(root, text="Add Edge (with weight)", width=20, command=self.add_edge).pack(pady=5)
        tk.Button(root, text="Visualize Graph", width=20, command=self.visualize_graph).pack(pady=5)
        tk.Button(root, text="Run Dijkstra", width=20, command=self.run_dijkstra).pack(pady=5)
        tk.Button(root, text="Run Bellman-Ford", width=20, command=self.run_bellman_ford).pack(pady=5)
        tk.Button(root, text="Run BFS (Unweighted)", width=20, command=self.run_bfs).pack(pady=5)
        tk.Button(root, text="Exit", width=20, command=root.quit).pack(pady=10)

    def add_node(self):
        node = simpledialog.askstring("Add Node", "Enter node name:")
        if node:
            self.graph.add_node(node)
            messagebox.showinfo("Node Added", f"Node '{node}' added successfully!")

    def add_edge(self):
        u = simpledialog.askstring("Add Edge", "Enter start node:")
        v = simpledialog.askstring("Add Edge", "Enter end node:")
        w = simpledialog.askfloat("Add Edge", "Enter edge weight:")
        if u and v and w is not None:
            self.graph.add_edge(u, v, weight=w)
            messagebox.showinfo("Edge Added", f"Edge ({u} → {v}) with weight {w} added!")

    def visualize_graph(self, path_edges=None):
        pos = nx.spring_layout(self.graph)
        plt.figure(figsize=(7, 5))
        nx.draw(self.graph, pos, with_labels=True, node_color='lightblue', node_size=1200, font_size=10, font_weight='bold')
        labels = nx.get_edge_attributes(self.graph, 'weight')
        nx.draw_networkx_edge_labels(self.graph, pos, edge_labels=labels)
        if path_edges:
            nx.draw_networkx_edges(self.graph, pos, edgelist=path_edges, edge_color='r', width=2)
        plt.title("Graph Visualization")
        plt.show()

    def run_dijkstra(self):
        if not self.graph:
            messagebox.showerror("Error", "Graph is empty!")
            return
        src = simpledialog.askstring("Dijkstra", "Enter source node:")
        dest = simpledialog.askstring("Dijkstra", "Enter destination node:")
        try:
            path = nx.dijkstra_path(self.graph, source=src, target=dest, weight='weight')
            cost = nx.dijkstra_path_length(self.graph, source=src, target=dest, weight='weight')
            path_edges = list(zip(path, path[1:]))
            self.visualize_graph(path_edges)
            messagebox.showinfo("Dijkstra Result", f"Shortest Path: {' → '.join(path)}\nTotal Cost: {cost}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def run_bellman_ford(self):
        if not self.graph:
            messagebox.showerror("Error", "Graph is empty!")
            return
        src = simpledialog.askstring("Bellman-Ford", "Enter source node:")
        dest = simpledialog.askstring("Bellman-Ford", "Enter destination node:")
        try:
            path = nx.bellman_ford_path(self.graph, source=src, target=dest, weight='weight')
            cost = nx.bellman_ford_path_length(self.graph, source=src, target=dest, weight='weight')
            path_edges = list(zip(path, path[1:]))
            self.visualize_graph(path_edges)
            messagebox.showinfo("Bellman-Ford Result", f"Shortest Path: {' → '.join(path)}\nTotal Cost: {cost}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def run_bfs(self):
        if not self.graph:
            messagebox.showerror("Error", "Graph is empty!")
            return
        src = simpledialog.askstring("BFS", "Enter source node:")
        dest = simpledialog.askstring("BFS", "Enter destination node:")
        try:
            path = nx.shortest_path(self.graph, source=src, target=dest)
            cost = len(path) - 1
            path_edges = list(zip(path, path[1:]))
            self.visualize_graph(path_edges)
            messagebox.showinfo("BFS Result", f"Path: {' → '.join(path)}\nSteps: {cost}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = ShortestPathApp(root)
    root.geometry("300x400")
    root.mainloop()
