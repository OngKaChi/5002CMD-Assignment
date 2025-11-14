class Graph:
    """A generic directed graph using adjacency lists."""
    def __init__(self):
        self.adjacency_list = {}

    def addVertex(self, vertex):
        """Add a vertex (node) to the graph."""
        if vertex not in self.adjacency_list:
            self.adjacency_list[vertex] = []

    def addEdge(self, from_vertex, to_vertex):
        """Add a directed edge from one vertex to another."""
        if from_vertex in self.adjacency_list and to_vertex in self.adjacency_list:
            if to_vertex not in self.adjacency_list[from_vertex]:
                self.adjacency_list[from_vertex].append(to_vertex)

    def removeEdge(self, from_vertex, to_vertex):
        """Remove a directed edge (unfollow)."""
        if from_vertex in self.adjacency_list and to_vertex in self.adjacency_list[from_vertex]:
            self.adjacency_list[from_vertex].remove(to_vertex)

    def listOutgoingAdjacentVertex(self, vertex):
        """Return all vertices that the given vertex follows."""
        return self.adjacency_list.get(vertex, [])

    def listIncomingEdges(self, vertex):
        """Return all vertices that follow the given vertex."""
        followers = []
        for v, edges in self.adjacency_list.items():
            if vertex in edges:
                followers.append(v)
        return followers
