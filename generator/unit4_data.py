"""
unit4_data.py - Unit IV: Graphs
Test item data and complete model solutions for Unit IV.
"""

TOPICS = [
    "Graphs and Their Representations (Matrix vs List vs Multilist)",
    "Graph Traversal Techniques",
    "Breadth-First Search (BFS) & Shortest Path Property",
    "Depth-First Search (DFS) & Edge Classifications",
    "Spanning Tree Principles & Fundamental Cycles",
    "Minimum Spanning Tree (MST) Concept & Cut/Cycle Properties",
    "Prim's Algorithm (Vertex-based Greedy Approach)",
    "Kruskal's Algorithm (Edge-based Greedy with DSU)"
]

MCQS = [
    {
        "q": "What is the space complexity of representing an undirected graph G = (V, E) using an Adjacency Matrix?",
        "opts": [
            "Θ(V + E)",
            "Θ(V^2), regardless of whether the graph is sparse or dense",
            "Θ(E^2)",
            "Θ(V * log V)"
        ]
    },
    {
        "q": "What is the space complexity of representing a graph G = (V, E) using an Adjacency List?",
        "opts": [
            "Θ(V^2)",
            "Θ(V + E) for directed graphs and Θ(V + 2E) for undirected graphs",
            "Θ(E * log V)",
            "Θ(V * E)"
        ]
    },
    {
        "q": "Which graph representation allows verifying whether an arbitrary edge (u, v) exists in strictly O(1) worst-case time?",
        "opts": [
            "Adjacency List",
            "Adjacency Matrix",
            "Edge List",
            "Adjacency Multilist"
        ]
    },
    {
        "q": "Which data structure is fundamentally utilized to implement Breadth-First Search (BFS)?",
        "opts": [
            "Last-In First-Out (LIFO) Stack",
            "First-In First-Out (FIFO) Queue",
            "Priority Queue (Min-Heap)",
            "Disjoint Set Forest"
        ]
    },
    {
        "q": "What is the time complexity of Breadth-First Search (BFS) and Depth-First Search (DFS) on a graph with V vertices and E edges represented using an Adjacency List?",
        "opts": [
            "O(V^2)",
            "O(V + E)",
            "O(E * log V)",
            "O(V * E)"
        ]
    },
    {
        "q": "In an unweighted graph, which traversal algorithm is guaranteed to find the shortest path (minimum number of edges) from a designated source vertex to all other reachable vertices?",
        "opts": [
            "Depth-First Search (DFS)",
            "Breadth-First Search (BFS)",
            "Pre-order Traversal",
            "Topological Sort"
        ]
    },
    {
        "q": "A Spanning Tree of a connected, undirected graph G with V vertices must possess which of the following set of properties?",
        "opts": [
            "It must contain all V vertices, exactly V - 1 edges, and be connected and acyclic.",
            "It must contain V edges and at least one cycle.",
            "It must contain all edges of the original graph.",
            "It is always unique for any given graph."
        ]
    },
    {
        "q": "What happens when an arbitrary non-tree edge e from graph G is added to a Spanning Tree T of G?",
        "opts": [
            "The spanning tree is disconnected into two components.",
            "Exactly one fundamental cycle is formed.",
            "The tree properties are preserved without forming any cycles.",
            "All edge weights are inverted."
        ]
    },
    {
        "q": "The Cut Property of Minimum Spanning Trees states that for any cut (S, V - S) of a connected graph G:",
        "opts": [
            "The heaviest edge crossing the cut must be included in the MST.",
            "The lightest (minimum-weight) edge crossing the cut belongs to at least one MST of G.",
            "No edge crossing the cut can belong to the MST.",
            "All edges crossing the cut have equal weights."
        ]
    },
    {
        "q": "Prim's algorithm builds a Minimum Spanning Tree by:",
        "opts": [
            "Sorting all edges globally and adding the smallest edge that does not create a cycle.",
            "Growing a single tree from an arbitrary starting vertex, greedily adding the minimum-weight edge connecting a tree vertex to a non-tree vertex.",
            "Finding all articulation points and removing them.",
            "Running BFS from every vertex simultaneously."
        ]
    },
    {
        "q": "Kruskal's algorithm for finding a Minimum Spanning Tree is fundamentally an:",
        "opts": [
            "Vertex-based greedy approach that maintains a single connected component throughout.",
            "Edge-based greedy approach that maintains a forest of trees, connecting them using lightest available edges.",
            "Dynamic programming algorithm that solves all-pairs shortest paths.",
            "Exhaustive backtracking search across all 2^E subgraphs."
        ]
    },
    {
        "q": "What is the time complexity of Kruskal's algorithm on a graph with V vertices and E edges when implemented using an efficient Disjoint Set Union (Union-Find) data structure?",
        "opts": [
            "O(V^2)",
            "O(E * log E) (which is equivalent to O(E * log V))",
            "O(V * E)",
            "O(E + V)"
        ]
    },
    {
        "q": "What is the time complexity of Prim's algorithm when implemented with an Adjacency Matrix and linear search for the minimum key vertex?",
        "opts": [
            "O(E * log V)",
            "O(V^2)",
            "O(V + E)",
            "O(V * log V)"
        ]
    },
    {
        "q": "If all edge weights in a connected, undirected graph G are distinct and positive, which of the following is TRUE?",
        "opts": [
            "The graph G has multiple different Minimum Spanning Trees with identical costs.",
            "The Minimum Spanning Tree of G is strictly unique.",
            "Prim's algorithm will fail to terminate.",
            "Kruskal's algorithm will produce a cycle."
        ]
    },
    {
        "q": "In a Depth-First Search traversal of a DIRECTED graph, an edge (u, v) where v was visited earlier and is an ancestor of u in the DFS tree is classified as a:",
        "opts": [
            "Tree edge",
            "Forward edge",
            "Back edge",
            "Cross edge"
        ]
    }
]

FITB = [
    "A graph where the total number of edges |E| is significantly smaller than |V|^2 is called a ____________ graph, for which an Adjacency List is the most space-efficient representation.",
    "In an unweighted graph, the traversal technique that computes the shortest path distance in terms of edge count is ____________.",
    "A Spanning Tree of a connected graph with V vertices contains exactly ____________ edges.",
    "Prim's algorithm follows a ____________-based greedy strategy, whereas Kruskal's algorithm follows an ____________-based greedy strategy.",
    "Kruskal's algorithm avoids forming cycles during edge selection by using the ____________ data structure."
]

TF = [
    {
        "q": "According to the Handshaking Lemma, the sum of the degrees of all vertices in any undirected graph is equal to twice the total number of edges (2*|E|).",
        "val": "True",
        "exp": "Every edge connects exactly two vertices, contributing exactly 1 to the degree of each incident vertex, so sum_{v in V} deg(v) = 2*|E|."
    },
    {
        "q": "Breadth-First Search (BFS) is guaranteed to find the shortest path in a graph where edges have varying non-negative weights.",
        "val": "False",
        "exp": "BFS only finds shortest paths in unweighted graphs (or graphs where all edge weights are identical). For graphs with general non-negative weights, Dijkstra's algorithm must be used."
    },
    {
        "q": "If every edge in a connected weighted graph has a unique, distinct weight, the graph has a unique Minimum Spanning Tree.",
        "val": "True",
        "exp": "By the Cut Property, the unique minimum-weight edge crossing any cut must be in the MST. Because all weights are distinct, every cut has a unique minimum edge, making the MST unique."
    },
    {
        "q": "Prim's algorithm and Kruskal's algorithm will always select edges in the exact same chronological sequence.",
        "val": "False",
        "exp": "Prim's algorithm maintains a single connected tree from an arbitrary starting vertex, whereas Kruskal's algorithm greedily picks the globally smallest edges across the entire graph, often producing a disconnected forest before uniting into a tree."
    },
    {
        "q": "In a Depth-First Search traversal of a directed graph, a Cross edge connects two vertices that have no ancestor-descendant relationship in the DFS forest.",
        "val": "True",
        "exp": "Cross edges in directed DFS connect a vertex u to an already visited vertex v in a different branch (or different tree of the forest) such that v is neither an ancestor nor a descendant of u."
    }
]

SHORT_QS = [
    "Compare the Adjacency Matrix and Adjacency List graph representations in terms of space complexity and edge lookup time.",
    "State the Handshaking Lemma for undirected graphs and explain why the number of vertices with odd degree must be even.",
    "Explain the role of the visited[] boolean array during graph traversals.",
    "Differentiate between Breadth-First Search (BFS) and Depth-First Search (DFS) in terms of data structures and traversal philosophy.",
    "Define a Spanning Tree and state two of its fundamental structural properties.",
    "What is a fundamental cycle, and how is it created from a spanning tree?",
    "State the Cut Property and the Cycle Property for Minimum Spanning Trees.",
    "Differentiate between Prim's algorithm and Kruskal's algorithm for finding an MST.",
    "Why does Kruskal's algorithm require the Disjoint Set Union (Union-Find) data structure?",
    "State the time complexity of Prim's algorithm when implemented using: (a) An Adjacency Matrix, and (b) An Adjacency List with a Binary Min-Heap."
]

LONG_QS = [
    "Provide an exhaustive comparative analysis of Graph Representations: Adjacency Matrix, Adjacency List, Adjacency Multilist, and Incidence Matrix. For each representation, provide memory requirements, algorithmic cost for standard operations (edge lookup, degree calculation, neighbor iteration), and recommend optimal use cases.",
    "Provide a comprehensive treatment of Breadth-First Search (BFS). Write the complete algorithm using a FIFO queue. Prove formally that BFS finds the shortest path in an unweighted graph. Trace the algorithm on a sample graph and construct the resulting BFS Spanning Tree, showing tree edges and cross edges.",
    "Explain Depth-First Search (DFS) in detail. Write the recursive algorithm and discuss its stack-based execution. Formally define the four edge classifications in directed graphs: (1) Tree edges, (2) Back edges, (3) Forward edges, and (4) Cross edges. State and prove the Parenthesis Theorem for discovery and finish times.",
    "Explain the concept of a Minimum Spanning Tree (MST). State and formally prove the Cut Property using an exchange argument. State the Cycle Property. Explain why greedy algorithms (Prim's and Kruskal's) are guaranteed to find the global optimum for the MST problem.",
    "Explain Prim's Algorithm for finding a Minimum Spanning Tree. Provide complete structured pseudocode. Explain how vertex keys and predecessor pointers are maintained. Analyze its time complexity using: (a) Simple arrays (O(V^2)), (b) Binary Min-Heap (O(E log V)), and (c) Fibonacci Heap (O(E + V log V)).",
    "Describe Kruskal's Algorithm for finding an MST. Provide the complete algorithm and explain how edge sorting and the Union-Find data structure operate together to detect cycles. Formally prove that Kruskal's algorithm always produces a Minimum Spanning Tree, and derive its time complexity O(E log E).",
    "Discuss four major practical applications of Graph Traversal algorithms: (a) Testing whether an undirected graph is Bipartite (2-colorable) using BFS, (b) Detecting cycles in a directed graph using DFS back edges, (c) Topological Sorting of Directed Acyclic Graphs (DAGs) using finish times, and (d) Finding all Connected Components in a disconnected graph.",
    "Explain the concepts of Fundamental Cycles and Fundamental Cut-sets in graph theory. Given a spanning tree T of graph G, explain how adding a non-tree chord creates a fundamental cycle, and how deleting a tree edge creates a fundamental cut-set. Discuss their relevance to Kirchhoff's Laws in circuit analysis.",
    "Conduct an in-depth comparative evaluation between Prim's and Kruskal's algorithms across six key criteria: (1) Operational paradigm (vertex-based vs edge-based), (2) Graph density suitability (dense vs sparse), (3) Time complexity with optimal data structures, (4) Memory requirements, (5) Behavior on disconnected graphs, and (6) Feasibility of distributed and parallel implementations.",
    "Explain Boruvka's Algorithm (Sollin's algorithm) for finding a Minimum Spanning Tree. Describe its multi-phase component-contraction mechanism. Prove that the number of connected components is halved in each phase, and derive its overall time complexity O(E log V)."
]

ALGO_QS = [
    "Write the complete algorithm and structured pseudocode for Breadth-First Search (BFS) starting from source vertex s. Maintain arrays for visited[], dist[] (distance from s), and parent[].",
    "Write the complete recursive algorithm and structured pseudocode for Depth-First Search (DFS) on a graph G. Include logic for maintaining global discovery time, dfn[], and finish time finish[].",
    "Write the complete algorithm and pseudocode for Prim's Minimum Spanning Tree algorithm using an array-based implementation with key[], parent[], and inMST[] arrays.",
    "Write the complete algorithm and pseudocode for Kruskal's Minimum Spanning Tree algorithm integrating Disjoint Set operations (MakeSet, Find, and WeightedUnion).",
    "Write an algorithm and structured pseudocode using Breadth-First Search (BFS) to determine whether a given connected undirected graph G = (V, E) is Bipartite (2-colorable). Output true if bipartite along with vertex color assignments, otherwise false."
]

NUM_QS = [
    "Consider an undirected connected graph G with vertices V = {1, 2, 3, 4, 5, 6} and adjacency lists:\n1: [2, 3]\n2: [1, 4, 5]\n3: [1, 5]\n4: [2, 6]\n5: [2, 3, 6]\n6: [4, 5]\n(a) Trace BFS starting from vertex 1. Display the state of the FIFO queue at each step, vertex visit order, and BFS spanning tree edges.\n(b) Trace DFS starting from vertex 1 (visiting the smallest numbered neighbor first). Display call stack contents, visit order, and DFS tree edges.",
    "Trace Prim's Algorithm step-by-step starting at vertex A on the weighted undirected graph with vertices {A, B, C, D, E, F} and edges:\n(A, B): 4, (A, C): 2, (B, C): 1, (B, D): 5, (C, D): 8, (C, E): 10, (D, E): 2, (D, F): 6, (E, F): 3.\nDisplay the key[] and parent[] arrays at each iteration, show the cut set, list edges added to the MST, and calculate the total MST weight.",
    "Trace Kruskal's Algorithm step-by-step on the exact same weighted graph from Problem 2:\n(a) List all edges sorted in non-decreasing order of weight.\n(b) Trace edge selection: show whether each edge is accepted or rejected (causes cycle), the state of the disjoint set forest after each union, and verify the total MST cost matches Prim's result.",
    "A disconnected graph has vertices V = {1, 2, 3, 4, 5, 6, 7, 8, 9} and edges:\nE = {(1, 2), (2, 3), (1, 3), (4, 5), (6, 7), (7, 8), (8, 9), (6, 9)}.\nTrace an outer driver loop that calls BFS to identify all connected components. Show the traversal order and vertices assigned to each component.",
    "An undirected graph has degree sequence d = [4, 4, 3, 3, 2, 2].\n(a) Using the Handshaking Lemma, calculate the exact number of edges |E| in the graph.\n(b) Using the Handshaking Lemma, prove whether a simple graph can exist with degree sequence [3, 3, 3, 2, 1]."
]

MCQ_SOLUTIONS = [
    ("B", "An Adjacency Matrix represents a graph with a V x V boolean/weight matrix. It requires V^2 storage locations regardless of how many edges exist, making it Θ(V^2) space."),
    ("B", "An Adjacency List allocates an array of V heads, and for each edge (u, v), stores 1 node in directed graphs (total V + E) or 2 nodes in undirected graphs (total V + 2E). Both are Θ(V + E)."),
    ("B", "In an Adjacency Matrix A, checking if edge (u, v) exists requires a single array lookup A[u][v], which executes in O(1) time. In an adjacency list, it requires searching the linked list of u taking O(deg(u)) time."),
    ("B", "Breadth-First Search systematically explores vertices level-by-level using a FIFO Queue to ensure vertices discovered first are visited and expanded first."),
    ("B", "In an adjacency list representation, every vertex is enqueued/dequeued once (O(V)) and every incident edge list is scanned once (O(E)). The total time is O(V + E)."),
    ("B", "In an unweighted graph, BFS explores vertices in increasing order of distance from source s (layer 1, layer 2, etc.). The first time a vertex v is dequeued, the path found is guaranteed to have the minimum number of edges."),
    ("A", "By definition, a Spanning Tree of a connected graph G = (V, E) is a subgraph that is a tree (connected, acyclic) and spans all V vertices. Any tree with V vertices has exactly V - 1 edges."),
    ("B", "Adding any non-tree edge (u, v) to a spanning tree T creates a unique cycle consisting of the edge (u, v) and the unique path in T connecting u and v. This is called a fundamental cycle."),
    ("B", "The Cut Property states that for any partition of vertices into S and V - S, the lightest edge crossing the cut must belong to a Minimum Spanning Tree of the graph."),
    ("B", "Prim's algorithm is a vertex-centric greedy algorithm: it starts at an arbitrary vertex, maintains a tree T, and at each step greedily adds the minimum-weight edge connecting T to a vertex outside T."),
    ("B", "Kruskal's algorithm is an edge-centric greedy algorithm: it sorts all edges globally by weight and iteratively adds the lightest edge that connects two distinct trees of the spanning forest (using Union-Find for cycle checks)."),
    ("B", "Sorting E edges takes O(E log E). Each edge requires at most 2 Find and 1 Union operations using Disjoint Sets taking O(E * α(V)). Since log E <= 2 log V, the overall time is O(E log E) = O(E log V)."),
    ("B", "With an adjacency matrix, at each of the V iterations, the algorithm scans an array of size V to find the minimum key vertex outside MST (O(V)), and scans row u of size V to update neighbor keys (O(V)). Total time = V * O(V) = O(V^2)."),
    ("B", "When all edge weights are distinct, every cut in the graph has a unique strictly lightest edge. By the Cut Property, this unique edge must be included, which guarantees that the Minimum Spanning Tree is unique."),
    ("C", "In directed DFS: (1) Tree edge: to unvisited vertex; (2) Back edge: to an ancestor in the current DFS path; (3) Forward edge: to a descendant in the DFS tree; (4) Cross edge: to a vertex that is neither ancestor nor descendant.")
]

FITB_SOLUTIONS = [
    "Sparse graph (where |E| << |V|^2).",
    "Breadth-First Search (BFS).",
    "V - 1 edges.",
    "Vertex-based; Edge-based.",
    "Disjoint Set Union (DSU / Union-Find)."
]

TF_SOLUTIONS = [
    ("True", "In an undirected graph, each edge (u, v) is incident to two endpoints, contributing 1 to deg(u) and 1 to deg(v). Summing all degrees counts each edge twice: sum deg(v) = 2*|E|."),
    ("False", "BFS assumes uniform edge weights of 1. If edge weights vary, a path with fewer edges may have a higher total weight than a path with more edges. Dijkstra's algorithm must be used."),
    ("True", "If all edge weights are distinct, every cut has a unique minimum-weight edge. By the cut property, this edge must belong to the MST, guaranteeing a single unique spanning tree."),
    ("False", "Prim's algorithm grows a single tree locally from an arbitrary vertex, while Kruskal's algorithm adds the globally lightest edges anywhere in the graph, creating a forest of trees before uniting them."),
    ("True", "Cross edges connect vertices across different branches of the DFS forest where neither endpoint is an ancestor of the other, which can only occur in directed graph DFS.")
]

SHORT_SOLUTIONS = [
    "Adjacency Matrix requires Θ(V^2) memory regardless of edge count, but checks edge existence in O(1) time. Adjacency List requires Θ(V + E) memory (optimal for sparse graphs where E << V^2), but checking edge existence requires traversing the list in O(deg(u)) time.",
    "The Handshaking Lemma states that sum_{v in V} deg(v) = 2*|E|. Because 2*|E| is always an even integer, the sum of all vertex degrees must be even. If there were an odd number of vertices with odd degrees, their sum would be odd, contradicting the lemma. Hence, the number of odd-degree vertices must be even.",
    "The visited[] boolean array tracks which vertices have already been discovered during traversal. It prevents revisiting vertices, breaking infinite loops caused by cycles in the graph and ensuring each vertex and edge is processed in linear time O(V + E).",
    "BFS uses a FIFO Queue, exploring vertices level-by-level in concentric rings of increasing distance from the source. DFS uses a LIFO Stack (or recursion), plunging along a path as deeply as possible before backtracking. BFS finds shortest paths in unweighted graphs; DFS is ideal for topological sort, cycle detection, and connectivity.",
    "A Spanning Tree of a connected undirected graph G = (V, E) is an acyclic connected subgraph containing all V vertices. Two fundamental properties: (1) It contains exactly V - 1 edges; (2) Adding any non-tree edge creates exactly one cycle; deleting any edge disconnects the tree.",
    "A fundamental cycle is a cycle formed by adding a single non-tree edge (chord) e = (u, v) from G into a spanning tree T. The cycle consists of the edge e together with the unique simple path in T connecting vertices u and v.",
    "Cut Property: For any cut (S, V - S) of graph G, the minimum-weight edge crossing the cut belongs to an MST. Cycle Property: For any cycle C in graph G, the strictly maximum-weight edge in C does NOT belong to any MST.",
    "Prim's algorithm is vertex-based: it starts at a single vertex and greedily grows a single connected tree by selecting the minimum-weight edge crossing the cut between the tree and non-tree vertices. Kruskal's algorithm is edge-based: it sorts all edges globally and adds the lightest edge that does not form a cycle, maintaining a forest of trees until unified.",
    "Kruskal's algorithm must determine whether adding edge (u, v) creates a cycle. The Disjoint Set Union (Union-Find) data structure efficiently maintains connected components: if Find(u) == Find(v), both endpoints are in the same component, so adding (u, v) creates a cycle; otherwise, Union(u, v) safely merges them in almost O(1) amortized time.",
    "(a) Adjacency Matrix: O(V^2), as each of the V iterations requires scanning an array of size V to find the minimum key vertex and update neighbors. (b) Adjacency List with Binary Min-Heap: O(E log V), as extracting the minimum key takes O(V log V) and edge relaxations take O(E log V)."
]

LONG_SOLUTIONS = [
    """Comparative Analysis of Graph Representations:

1. Adjacency Matrix:
- Structure: A 2D array A[V][V] where A[u][v] = 1 (or edge weight w) if (u, v) in E, else 0 (or infinity).
- Space Complexity: Θ(V^2).
- Edge Lookup (u, v): O(1).
- Degree of vertex u: O(V) (must scan row u).
- Iterate over neighbors of u: O(V).
- Best used for: Dense graphs where E is close to V^2, or small graphs where O(1) edge lookup is critical.

2. Adjacency List:
- Structure: An array of V linked lists or dynamic vectors, where list[u] stores all vertices adjacent to u.
- Space Complexity: Θ(V + E) (for directed: V + E; for undirected: V + 2E).
- Edge Lookup (u, v): O(deg(u)) = O(V) worst case.
- Degree of vertex u: O(1) if list size is cached, else O(deg(u)).
- Iterate over neighbors of u: O(deg(u)) (optimal!).
- Best used for: Sparse graphs (E << V^2), traversal algorithms (BFS, DFS), and most real-world networks.

3. Adjacency Multilist:
- Structure: Used primarily for undirected graphs. Each edge is represented by a single node shared between two adjacency lists (one for each endpoint), containing pointers to next edges incident on u and v.
- Space: Θ(V + E), exactly 1 node per edge.
- Best used for: Algorithms where edge markings, edge deletion, or fast bidirectional updates are needed.

4. Incidence Matrix:
- Structure: A 2D matrix M of size V x E, where M[u][e] = 1 if vertex u is an endpoint of edge e.
- Space Complexity: Θ(V * E).
- Best used for: Theoretical graph algorithms, algebraic graph theory, and electrical network modeling.""",

    """Comprehensive Treatment of Breadth-First Search (BFS):

1. Algorithm Specification:
Algorithm BFS(G, s) {
    for each vertex v in V do {
        visited[v] = false;
        dist[v] = infinity;
        parent[v] = null;
    }
    visited[s] = true;
    dist[s] = 0;
    Queue Q = empty;
    Enqueue(Q, s);
    while (not IsEmpty(Q)) do {
        u = Dequeue(Q);
        for each neighbor v in Adj[u] do {
            if (not visited[v]) then {
                visited[v] = true;
                dist[v] = dist[u] + 1;
                parent[v] = u;
                Enqueue(Q, v);
            }
        }
    }
}

2. Proof of Shortest Path Property in Unweighted Graphs:
Theorem: For every vertex v in V, dist[v] assigned by BFS equals the shortest path distance delta(s, v).
Proof by Induction on distance d:
- Base Case: For d = 0, s is visited with dist[s] = 0 = delta(s, s). True.
- Queue Monotonicity Property: At any time, the queue contains vertices with distances d and d + 1 only, ordered monotonically.
- Inductive Step: Suppose all vertices with delta(s, u) <= d have dist[u] = delta(s, u).
Let v be a vertex with delta(s, v) = d + 1. There exists some predecessor u on the shortest path such that delta(s, u) = d and (u, v) in E.
By hypothesis, dist[u] = d. When u is dequeued, if v is unvisited, BFS sets dist[v] = dist[u] + 1 = d + 1 = delta(s, v).
Because of FIFO ordering, v cannot be reached through a longer path before u is processed. Hence dist[v] = delta(s, v). Q.E.D.

3. BFS Spanning Tree:
The predecessor edges (parent[v], v) for all v with parent[v] != null form a spanning tree of the connected component.
Edges in G are partitioned into:
- Tree Edges: Edges belonging to the BFS tree.
- Cross Edges: Non-tree edges (u, v) where |dist[u] - dist[v]| <= 1.""",

    """Depth-First Search (DFS) and Edge Classifications:

1. Recursive Algorithm:
Algorithm DFS(G) {
    for each vertex u in V do {
        visited[u] = false;
        parent[u] = null;
    }
    time = 0;
    for each vertex u in V do {
        if (not visited[u]) then
            DFS_Visit(u);
    }
}

Algorithm DFS_Visit(u) {
    visited[u] = true;
    dfn[u] = ++time; // Discovery timestamp
    for each neighbor v in Adj[u] do {
        if (not visited[v]) then {
            parent[v] = u;
            // (u, v) is a Tree Edge
            DFS_Visit(v);
        } else if (dfn[v] < dfn[u] and finish[v] == 0) {
            // v is an active ancestor: (u, v) is a Back Edge
        } else if (dfn[v] > dfn[u]) {
            // v is a descendant: (u, v) is a Forward Edge
        } else {
            // v is in a completed branch: (u, v) is a Cross Edge
        }
    }
    finish[u] = ++time; // Finish timestamp
}

2. Parenthesis Theorem:
For any two vertices u and v, exactly one of the following three conditions holds:
(a) The intervals [dfn[u], finish[u]] and [dfn[v], finish[v]] are entirely disjoint (neither is an ancestor of the other).
(b) [dfn[u], finish[u]] is strictly contained within [dfn[v], finish[v]] (u is a descendant of v).
(c) [dfn[v], finish[v]] is strictly contained within [dfn[u], finish[u]] (v is a descendant of u).""",

    """Minimum Spanning Tree: Theorems and Cut Property Proof:

1. Problem Definition:
Given a connected, undirected graph G = (V, E) with weight function w: E -> R, find an acyclic subgraph T = (V, E_T) with E_T subset E such that |E_T| = |V| - 1 and total weight w(T) = sum_{e in E_T} w(e) is minimized.

2. The Cut Property Theorem:
Theorem: Let G = (V, E) be a connected undirected graph with real-valued edge weights. Let (S, V - S) be any cut of G. If edge e = (u, v) is a light edge crossing (S, V - S) (i.e., w(e) <= w(e') for all edges e' crossing the cut), then e belongs to some Minimum Spanning Tree of G.

Proof by Exchange Argument:
Let T be an MST of G.
Case 1: If e in T, then e belongs to MST T, and the theorem holds trivially.
Case 2: Suppose e not in T.
Adding e = (u, v) to T creates a unique fundamental cycle C.
Because u in S and v in V - S, the cycle C must cross the cut (S, V - S) at least once more through some other edge e' = (x, y) with x in S, y in V - S (e' != e).
Consider the new spanning tree T' = T - {e'} + {e}.
- T' spans all vertices and has |V| - 1 edges with no cycles, so T' is a valid spanning tree.
- The total weight is: w(T') = w(T) - w(e') + w(e).
Since e is a light edge crossing the cut, w(e) <= w(e').
Therefore, w(T') <= w(T).
Since T was an MST, w(T) <= w(T'), which implies w(T') = w(T).
Thus, T' is also a Minimum Spanning Tree of G, and e belongs to T'. Q.E.D.""",

    """Prim's Algorithm and Complexity Analysis:

1. Algorithm Specification:
Algorithm Prim(G, w, r) {
    for each vertex u in V do {
        key[u] = infinity;
        parent[u] = null;
        inMST[u] = false;
    }
    key[r] = 0;
    for i = 1 to |V| do {
        u = ExtractMin(V - inMST); // Vertex with minimum key not in MST
        inMST[u] = true;
        for each neighbor v in Adj[u] do {
            if (not inMST[v] and w(u, v) < key[v]) then {
                key[v] = w(u, v);
                parent[v] = u;
            }
        }
    }
}

2. Complexity Across Data Structures:
(a) Adjacency Matrix + Array:
- ExtractMin scans array of size V: O(V) per step => V * O(V) = O(V^2).
- Updating keys scans row of size V: O(V) per step => V * O(V) = O(V^2).
- Total Time: O(V^2). (Optimal for dense graphs where E approx V^2).

(b) Adjacency List + Binary Min-Heap:
- Heap contains at most V vertices.
- ExtractMin takes O(log V) => V * O(log V) = O(V log V).
- DecreaseKey takes O(log V) and is called at most once per edge => E * O(log V) = O(E log V).
- Total Time: O((V + E) log V) = O(E log V). (Optimal for sparse graphs).

(c) Adjacency List + Fibonacci Heap:
- ExtractMin takes O(log V) amortized => O(V log V).
- DecreaseKey takes O(1) amortized => O(E).
- Total Time: O(E + V log V).""",

    """Kruskal's Algorithm: Specification, Proof, and Complexity:

1. Algorithm Specification:
Algorithm Kruskal(G, w) {
    A = empty; // MST edge set
    for each vertex v in V do
        MakeSet(v);
    Sort all edges E in non-decreasing order of weight w;
    for each edge (u, v) in sorted E do {
        if (Find(u) != Find(v)) then {
            A = A union {(u, v)};
            WeightedUnion(Find(u), Find(v));
        }
    }
    return A;
}

2. Proof of Correctness:
Let A be the set of edges selected by Kruskal's algorithm at any stage.
We prove by induction that A is always a subset of some MST T.
- Base Case: A = empty is trivially a subset of any MST.
- Inductive Step: Suppose A is a subset of some MST T. Let e = (u, v) be the next edge chosen.
Since Find(u) != Find(v), e connects two different trees in the forest formed by A.
Let C1 be the connected component containing u.
Consider the cut (C1, V - C1).
Edge e crosses this cut. Moreover, since edges are considered in non-decreasing order, e is the lightest edge in the entire graph connecting C1 to any other component that has not yet been considered.
By the Cut Property, e is a safe edge for A.
Thus A union {e} is a subset of some MST.
When |A| = |V| - 1, A is a full Minimum Spanning Tree. Q.E.D.

3. Time Complexity:
- Sorting edges: O(E log E).
- MakeSet: |V| operations => O(V).
- 2|E| Find and |V| - 1 Union operations with Path Compression => O(E * α(V)).
- Since E < V^2, log E < 2 log V => O(E log E) = O(E log V).
- Total Time: O(E log V).""",

    """Practical Applications of Graph Traversals:

1. Bipartite Graph Testing (2-Coloring) via BFS:
A graph is bipartite if and only if it contains no odd-length cycles.
Algorithm: Run BFS. Assign color 0 to source s.
For each edge (u, v):
- If v is unvisited, set color[v] = 1 - color[u].
- If v is already visited and color[v] == color[u], an odd cycle exists; return false (not bipartite).
If BFS completes with no conflicts, graph is bipartite. Time: O(V + E).

2. Cycle Detection in Directed Graphs via DFS:
Algorithm: Maintain a recursion stack array inStack[u] during DFS.
- When visiting u, set inStack[u] = true.
- If an edge (u, v) leads to a vertex with inStack[v] == true, (u, v) is a Back Edge, which completes a directed cycle.
- Upon finishing u, set inStack[u] = false.
Graph has a directed cycle <=> a back edge is found. Time: O(V + E).

3. Topological Sorting of DAGs:
A topological sort of a Directed Acyclic Graph is a linear ordering of vertices such that for every directed edge (u, v), u appears before v.
Algorithm: Run DFS on G. As each vertex u finishes (post-order), push u onto the front of a linked list.
The resulting list is a valid topological sort. Time: O(V + E).

4. Connected Components in Undirected Graphs:
Initialize visited array to false.
Loop through all vertices 1 to V. If vertex i is not visited, increment component count and launch BFS(i) or DFS(i), marking all reachable vertices as belonging to component k. Time: O(V + E).""",

    """Fundamental Cycles and Fundamental Cut-sets:

1. Fundamental Cycles:
Let T = (V, E_T) be a spanning tree of connected graph G = (V, E).
The edges in E - E_T are called chords or cotree edges.
- There are exactly |E| - (|V| - 1) = |E| - |V| + 1 chords.
- Adding any single chord e = (u, v) to T creates exactly one cycle C_e, called a fundamental cycle.
- The set of all |E| - |V| + 1 fundamental cycles forms a basis for the cycle space of graph G: any cycle in G can be expressed as a linear combination (symmetric difference XOR) of fundamental cycles.

2. Fundamental Cut-sets:
Let e_t be an edge in the spanning tree T.
Deleting e_t disconnects T into two trees T1 and T2 with vertex sets V1 and V2.
- The set of all edges in G that have one endpoint in V1 and one in V2 is called a fundamental cut-set with respect to e_t.
- Each fundamental cut-set contains exactly ONE tree edge (e_t) and zero or more chords.
- There are exactly |V| - 1 fundamental cut-sets, forming a basis for the cut space of G.

3. Electrical Circuit Relevance:
- Fundamental cycles correspond to Kirchhoff's Voltage Law (KVL): the sum of voltages around every fundamental cycle is zero (Mesh Current Method).
- Fundamental cut-sets correspond to Kirchhoff's Current Law (KCL): the sum of currents through every fundamental cut-set is zero (Node Voltage Method).""",

    """Comparative Evaluation: Prim's vs Kruskal's Algorithms:

1. Operational Philosophy:
- Prim: Grows a single connected tree from an arbitrary root vertex, maintaining a cut (Tree, Non-Tree).
- Kruskal: Greedily selects globally lightest edges, maintaining a forest of trees until components merge.

2. Graph Density Suitability:
- Dense Graphs (|E| approx |V|^2): Prim's with an adjacency matrix runs in O(V^2), outperforming Kruskal's O(V^2 log V). Prim is superior.
- Sparse Graphs (|E| approx |V|): Kruskal's with binary heap runs in O(E log V) approx O(V log V), highly efficient and simple to code.

3. Implementation Overhead:
- Prim requires priority queue with DecreaseKey operation (or complex index mapping).
- Kruskal requires simple edge sorting and a lightweight Disjoint Set Union (DSU) structure.

4. Disconnected Graphs:
- Prim's standard algorithm only constructs an MST for the component containing the start vertex.
- Kruskal's algorithm naturally constructs a Minimum Spanning Forest (MSF) across all connected components without modification.

5. Parallelization Potential:
- Prim is inherently sequential (each step depends on the current tree).
- Kruskal can be parallelized during edge sorting, but Union-Find creates concurrency contention. Boruvka's algorithm is preferred for parallel MSTs.""",

    """Boruvka's Algorithm for Minimum Spanning Trees:

1. History and Concept:
Invented by Otakar Boruvka in 1926 (predating Prim and Kruskal) to design an efficient electrical grid for Bohemia. It combines edge-based and vertex-based ideas.

2. Algorithm Phases:
Initially, each vertex is its own component (forest of V trees).
In each phase:
- For every connected component C in the current forest, find the minimum-weight edge connecting C to a different component.
- Add all such identified minimum edges simultaneously to the MST (breaking ties using unique edge IDs).
- Contract the connected components.
- Repeat until only 1 component remains.

3. Logarithmic Phase Bound:
In each phase, every component is merged with at least one other component.
Therefore, the number of connected components is reduced by at least a factor of 2 in each phase:
Phase 0: V components
Phase 1: <= V/2 components
Phase 2: <= V/4 components
Phase k: <= V / 2^k components.
The algorithm terminates when V / 2^k = 1 => k = ceil(log2 V) phases.

4. Time Complexity:
In each phase, scanning all edges across components takes O(E) time.
Total Time = (Number of phases) * (Work per phase) = O(E * log V).
Boruvka's algorithm is exceptionally well-suited for parallel and distributed computing because all components find their lightest edges simultaneously without centralized coordination."""
]

ALGO_SOLUTIONS = [
    """Algorithm BFS(G, s)
// Input: Graph G represented as Adjacency List Adj[], source vertex s
// Output: dist[] stores shortest distance from s; parent[] stores BFS tree
1. for each vertex u in V do {
2.     visited[u] = false;
3.     dist[u] = infinity;
4.     parent[u] = null;
5. }
6. visited[s] = true;
7. dist[s] = 0;
8. Queue Q = CreateQueue();
9. Enqueue(Q, s);
10. while (not IsEmpty(Q)) do {
11.    u = Dequeue(Q);
12.    for each neighbor v in Adj[u] do {
13.        if (not visited[v]) then {
14.            visited[v] = true;
15.            dist[v] = dist[u] + 1;
16.            parent[v] = u;
17.            Enqueue(Q, v);
18.        }
19.    }
20. }""",

    """Algorithm DFS(G)
// Input: Graph G represented as Adjacency List Adj[]
// Output: Discovery time dfn[], finish time finish[], and parent[] tree
1. for each vertex u in V do {
2.     visited[u] = false;
3.     parent[u] = null;
4. }
5. global_time = 0;
6. for each vertex u in V do {
7.     if (not visited[u]) then
8.         DFS_Visit(u);
9. }

Algorithm DFS_Visit(u)
1. visited[u] = true;
2. dfn[u] = ++global_time;
3. for each neighbor v in Adj[u] do {
4.     if (not visited[v]) then {
5.         parent[v] = u;
6.         DFS_Visit(v);
7.     }
8. }
9. finish[u] = ++global_time;""",

    """Algorithm PrimMST(G, w, r)
// Input: Graph G with weight matrix w[][], root vertex r
// Output: parent[] stores the Minimum Spanning Tree
1. for each vertex u in V do {
2.     key[u] = infinity;
3.     parent[u] = null;
4.     inMST[u] = false;
5. }
6. key[r] = 0;
7. for count = 1 to |V| do {
8.     // Find vertex u with minimum key not yet in MST
9.     min_val = infinity; u = -1;
10.    for v = 1 to |V| do {
11.        if (not inMST[v] and key[v] < min_val) then {
12.            min_val = key[v]; u = v;
13.        }
14.    }
15.    inMST[u] = true;
16.    for v = 1 to |V| do {
17.        if (w[u][v] > 0 and not inMST[v] and w[u][v] < key[v]) then {
18.            key[v] = w[u][v];
19.            parent[v] = u;
20.        }
21.    }
22. }""",

    """Algorithm KruskalMST(G, w)
// Input: Connected weighted graph G = (V, E) with weights w
// Output: Set of edges T forming the Minimum Spanning Tree
1. T = empty;
2. for each vertex v in V do
3.     MakeSet(v);
4. Sort all edges in E in non-decreasing order of weight w;
5. for each edge e = (u, v) in sorted E do {
6.     root_u = Find(u);
7.     root_v = Find(v);
8.     if (root_u != root_v) then {
9.         T = T union {(u, v)};
10.        WeightedUnion(root_u, root_v);
11.        if (|T| == |V| - 1) then
12.            break; // Spanning tree complete
13.    }
14. }
15. return T;""",

    """Algorithm IsBipartite(G, s)
// Input: Connected graph G, starting vertex s
// Output: true with color[] if bipartite; false otherwise
1. for each vertex u in V do
2.     color[u] = -1; // Uncolored
3. color[s] = 0;      // Assign initial color
4. Queue Q = CreateQueue();
5. Enqueue(Q, s);
6. while (not IsEmpty(Q)) do {
7.     u = Dequeue(Q);
8.     for each neighbor v in Adj[u] do {
9.         if (color[v] == -1) then {
10.            color[v] = 1 - color[u]; // Alternate color (0 <-> 1)
11.            Enqueue(Q, v);
12.        } else if (color[v] == color[u]) then {
13.            return false; // Same color on both endpoints => Odd cycle!
14.        }
15.    }
16. }
17. return true; // 2-colorable (Bipartite)"""
]

NUM_SOLUTIONS = [
    """Problem 1 Solution: BFS and DFS on Graph G (V = {1..6})
Adjacency Lists:
1: [2, 3], 2: [1, 4, 5], 3: [1, 5], 4: [2, 6], 5: [2, 3, 6], 6: [4, 5].

(a) Breadth-First Search (BFS) from source s = 1:
- Step 1: visited[1] = true, dist[1] = 0. Enqueue(1). Queue: [1].
- Step 2: Dequeue 1. Neighbors are 2, 3.
  visited[2] = true, dist[2] = 1, parent[2] = 1. Enqueue(2).
  visited[3] = true, dist[3] = 1, parent[3] = 1. Enqueue(3).
  Queue: [2, 3]. Tree Edges added: (1, 2), (1, 3).
- Step 3: Dequeue 2. Neighbors are 1 (visited), 4, 5.
  visited[4] = true, dist[4] = 2, parent[4] = 2. Enqueue(4).
  visited[5] = true, dist[5] = 2, parent[5] = 2. Enqueue(5).
  Queue: [3, 4, 5]. Tree Edges added: (2, 4), (2, 5).
- Step 4: Dequeue 3. Neighbors 1, 5 are already visited. Edge (3, 5) is a cross edge.
  Queue: [4, 5].
- Step 5: Dequeue 4. Neighbors are 2 (visited), 6.
  visited[6] = true, dist[6] = 3, parent[6] = 4. Enqueue(6).
  Queue: [5, 6]. Tree Edge added: (4, 6).
- Step 6: Dequeue 5. Neighbors 2, 3, 6 are all visited. Edge (5, 6) is a cross edge.
  Queue: [6].
- Step 7: Dequeue 6. All neighbors visited. Queue empty.
BFS Vertex Visit Order: 1, 2, 3, 4, 5, 6.
BFS Spanning Tree Edges: {(1, 2), (1, 3), (2, 4), (2, 5), (4, 6)}.

(b) Depth-First Search (DFS) from s = 1 (smallest neighbor first):
- Visit 1: Call Stack: [1]
- From 1, visit 2: Call Stack: [1, 2]. Tree edge (1, 2).
- From 2, visit 4: Call Stack: [1, 2, 4]. Tree edge (2, 4).
- From 4, visit 6: Call Stack: [1, 2, 4, 6]. Tree edge (4, 6).
- From 6, neighbor 4 visited; visit neighbor 5: Call Stack: [1, 2, 4, 6, 5]. Tree edge (6, 5).
- From 5, neighbor 2 visited (back edge (5, 2)); visit neighbor 3: Call Stack: [1, 2, 4, 6, 5, 3]. Tree edge (5, 3).
- From 3, neighbors 1 and 5 visited (back edge (3, 1)).
- Backtrack 3 -> 5 -> 6 -> 4 -> 2 -> 1.
DFS Visit Order: 1, 2, 4, 6, 5, 3.
DFS Spanning Tree Edges: {(1, 2), (2, 4), (4, 6), (6, 5), (5, 3)}.""",

    """Problem 2 Solution: Prim's Algorithm Trace starting at Vertex A
Vertices: {A, B, C, D, E, F}.
Edges: (A,B):4, (A,C):2, (B,C):1, (B,D):5, (C,D):8, (C,E):10, (D,E):2, (D,F):6, (E,F):3.

Initialization:
key = [A:0, B:inf, C:inf, D:inf, E:inf, F:inf], parent = [all null], inMST = [all false].

- Iteration 1: ExtractMin -> A (key 0). inMST[A] = true.
  Neighbors of A:
  B: key[B] updated to 4, parent[B] = A.
  C: key[C] updated to 2, parent[C] = A.
  Keys: [B:4, C:2, D:inf, E:inf, F:inf].

- Iteration 2: ExtractMin -> C (key 2). inMST[C] = true. Edge added: (A, C) [wt 2].
  Neighbors of C:
  B: w(C, B) = 1 < key[B] (4) => key[B] = 1, parent[B] = C.
  D: w(C, D) = 8 < key[D] (inf) => key[D] = 8, parent[D] = C.
  E: w(C, E) = 10 < key[E] (inf) => key[E] = 10, parent[E] = C.
  Keys: [B:1, D:8, E:10, F:inf].

- Iteration 3: ExtractMin -> B (key 1). inMST[B] = true. Edge added: (C, B) [wt 1].
  Neighbors of B:
  D: w(B, D) = 5 < key[D] (8) => key[D] = 5, parent[D] = B.
  Keys: [D:5, E:10, F:inf].

- Iteration 4: ExtractMin -> D (key 5). inMST[D] = true. Edge added: (B, D) [wt 5].
  Neighbors of D:
  E: w(D, E) = 2 < key[E] (10) => key[E] = 2, parent[E] = D.
  F: w(D, F) = 6 < key[F] (inf) => key[F] = 6, parent[F] = D.
  Keys: [E:2, F:6].

- Iteration 5: ExtractMin -> E (key 2). inMST[E] = true. Edge added: (D, E) [wt 2].
  Neighbors of E:
  F: w(E, F) = 3 < key[F] (6) => key[F] = 3, parent[F] = E.
  Keys: [F:3].

- Iteration 6: ExtractMin -> F (key 3). inMST[F] = true. Edge added: (E, F) [wt 3].

Final MST Edges Selected:
1. (A, C) with weight 2
2. (C, B) with weight 1
3. (B, D) with weight 5
4. (D, E) with weight 2
5. (E, F) with weight 3

Total Minimum Spanning Tree Weight = 2 + 1 + 5 + 2 + 3 = 13.""",

    """Problem 3 Solution: Kruskal's Algorithm Trace on Problem 2 Graph
Sorted Edges by Weight:
1. (B, C) : 1
2. (A, C) : 2
3. (D, E) : 2
4. (E, F) : 3
5. (A, B) : 4
6. (B, D) : 5
7. (D, F) : 6
8. (C, D) : 8
9. (C, E) : 10

Initial Sets: {A}, {B}, {C}, {D}, {E}, {F}.

Step 1: Edge (B, C), wt 1.
Find(B) = B, Find(C) = C (different).
Action: ACCEPT. Add (B, C). Union({B}, {C}) -> Sets: {B, C}, {A}, {D}, {E}, {F}.

Step 2: Edge (A, C), wt 2.
Find(A) = A, Find(C) = B (different).
Action: ACCEPT. Add (A, C). Union({A}, {B, C}) -> Sets: {A, B, C}, {D}, {E}, {F}.

Step 3: Edge (D, E), wt 2.
Find(D) = D, Find(E) = E (different).
Action: ACCEPT. Add (D, E). Union({D}, {E}) -> Sets: {A, B, C}, {D, E}, {F}.

Step 4: Edge (E, F), wt 3.
Find(E) = D, Find(F) = F (different).
Action: ACCEPT. Add (E, F). Union({D, E}, {F}) -> Sets: {A, B, C}, {D, E, F}.

Step 5: Edge (A, B), wt 4.
Find(A) = A, Find(B) = A (SAME SET!).
Action: REJECT (would form cycle A-C-B-A).

Step 6: Edge (B, D), wt 5.
Find(B) = A, Find(D) = D (different).
Action: ACCEPT. Add (B, D). Union({A, B, C}, {D, E, F}) -> Sets: {A, B, C, D, E, F}.

Spanning Tree now has |V| - 1 = 6 - 1 = 5 edges. Algorithm terminates!

Final MST Edges Selected:
(B, C) [wt 1], (A, C) [wt 2], (D, E) [wt 2], (E, F) [wt 3], (B, D) [wt 5].
Total MST Weight = 1 + 2 + 2 + 3 + 5 = 13.
Verification: The total MST cost 13 exactly matches the result from Prim's Algorithm!""",

    """Problem 4 Solution: Discovering Connected Components via BFS
Graph G: V = {1..9}, E = {(1,2), (2,3), (1,3), (4,5), (6,7), (7,8), (8,9), (6,9)}.
Initialize: visited[1..9] = all false. component_count = 0.

Outer Driver Loop:
- i = 1: visited[1] is false.
  component_count = 1.
  Launch BFS(1):
  Enqueue 1. Visit 2 (enqueue), Visit 3 (enqueue).
  Process 2: neighbor 3 visited.
  Process 3: all visited.
  Component 1 discovered: Vertices {1, 2, 3}.

- i = 2, 3: Already visited. Skip.

- i = 4: visited[4] is false.
  component_count = 2.
  Launch BFS(4):
  Enqueue 4. Visit 5 (enqueue).
  Process 5: all visited.
  Component 2 discovered: Vertices {4, 5}.

- i = 5: Already visited. Skip.

- i = 6: visited[6] is false.
  component_count = 3.
  Launch BFS(6):
  Enqueue 6. Visit 7 (enqueue), Visit 9 (enqueue).
  Process 7: Visit 8 (enqueue).
  Process 9: neighbor 8 visited.
  Process 8: all visited.
  Component 3 discovered: Vertices {6, 7, 8, 9}.

- i = 7, 8, 9: Already visited. Skip.

Final Result: The graph contains 3 Connected Components:
Component 1: {1, 2, 3} (3 vertices, 3 edges - triangle)
Component 2: {4, 5} (2 vertices, 1 edge)
Component 3: {6, 7, 8, 9} (4 vertices, 4 edges - 4-cycle)""",

    """Problem 5 Solution: Handshaking Lemma Calculations

(a) Given degree sequence d = [4, 4, 3, 3, 2, 2]:
Number of vertices |V| = 6.
Sum of degrees = 4 + 4 + 3 + 3 + 2 + 2 = 18.
By the Handshaking Lemma:
sum_{v in V} deg(v) = 2 * |E|
18 = 2 * |E| => |E| = 18 / 2 = 9 edges.
Result: The graph contains exactly 9 edges.

(b) Test whether a simple graph can exist with degree sequence [3, 3, 3, 2, 1]:
Vertices = 5.
Degrees: 3, 3, 3, 2, 1.
Odd-degree vertices are those with degree 3, 3, 3, 1 (count = 4).
Sum of degrees = 3 + 3 + 3 + 2 + 1 = 12 (even number, 2*E = 12 => E = 6).
However, test whether a SIMPLE graph (no self-loops, no parallel edges) can exist using the Havel-Hakimi Theorem:
- Initial sequence: [3, 3, 3, 2, 1]
- Remove largest degree 3: subtract 1 from the next 3 largest degrees (3, 3, 2):
  Remaining: [3-1, 3-1, 2-1, 1] = [2, 2, 1, 1]
- Remove largest degree 2: subtract 1 from next 2 largest (2, 1):
  Remaining: [2-1, 1-1, 1] = [1, 0, 1] -> Sorted: [1, 1, 0]
- Remove largest degree 1: subtract 1 from next 1:
  Remaining: [1-1, 0] = [0, 0].
All remaining degrees are 0.
Conclusion: Yes, a simple graph with degree sequence [3, 3, 3, 2, 1] CAN exist!"""
]
