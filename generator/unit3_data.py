"""
unit3_data.py - Unit III: Sets
Test item data and complete model solutions for Unit III.
"""

TOPICS = [
    "Disjoint Sets Concept & Tree Representation",
    "Disjoint Set Operations (MakeSet, Find, Union)",
    "Simple Union and Simple Find",
    "Weighted Union (Union by Rank / Size)",
    "Collapsing Find (Path Compression)",
    "Amortized Complexity & Inverse Ackermann Function",
    "Bi-Connected Graphs & Redundancy",
    "Finding Articulation Points (Cut-Vertices)",
    "DFS Tree, dfn[u], and low[u] Calculation",
    "Finding Bi-Connected Components"
]

MCQS = [
    {
        "q": "In the standard array-based representation of disjoint sets, how are sets structured?",
        "opts": [
            "As a hash table with linked collision lists.",
            "As trees of elements where each child stores a pointer/index to its parent, and the root represents the set.",
            "As a single continuous sorted array of elements.",
            "As an undirected adjacency matrix."
        ]
    },
    {
        "q": "In an array representation parent[1..n] of disjoint sets, what value does the root node r of a set typically store?",
        "opts": [
            "A positive integer indicating the index of the root itself.",
            "0 (zero) or a negative integer whose absolute value represents the tree size (number of elements) or tree rank.",
            "The value infinity.",
            "A pointer to the leftmost leaf node."
        ]
    },
    {
        "q": "What is the primary drawback of using the Simple Union operation without considering tree sizes or depths?",
        "opts": [
            "It requires dynamic memory reallocation at every step.",
            "It can construct degenerate, highly skewed trees of height O(n), causing Find operations to degrade to O(n) time.",
            "It cannot support more than 2 elements per set.",
            "It causes cycle formation in the disjoint set trees."
        ]
    },
    {
        "q": "What is the worst-case time complexity of executing a sequence of n - 1 Simple Union operations followed by m Simple Find operations?",
        "opts": [
            "O(m + n)",
            "O(m * log n)",
            "O(m * n)",
            "O(n^2)"
        ]
    },
    {
        "q": "What is the operational rule of the Weighted Union (Union by Size / Rank) algorithm?",
        "opts": [
            "Always attach the tree with more nodes as a child of the tree with fewer nodes.",
            "Always make the root of the tree with fewer nodes (or smaller rank) a direct child of the root of the tree with more nodes (or larger rank).",
            "Randomly pick one of the two roots to become the parent.",
            "Merge all nodes into a flat linked list."
        ]
    },
    {
        "q": "If tree T with k nodes is constructed using the Weighted Union rule, what is the maximum possible height of T?",
        "opts": [
            "k",
            "ceil(k / 2)",
            "floor(log2(k)) + 1",
            "2 * log2(k)"
        ]
    },
    {
        "q": "What is the time complexity of executing n - 1 Weighted Union operations and m Simple Find operations on n elements?",
        "opts": [
            "O(n + m * log n)",
            "O(m * n)",
            "O(m + n)",
            "O(n^2)"
        ]
    },
    {
        "q": "How does the Collapsing Find (Path Compression) algorithm modify the disjoint set tree during a Find(i) operation?",
        "opts": [
            "It deletes all intermediate nodes on the path from i to the root.",
            "It makes every node along the path from node i up to the root point directly to the root node.",
            "It reverses the direction of all pointers along the search path.",
            "It sorts the nodes along the search path in increasing order."
        ]
    },
    {
        "q": "What is the amortized time complexity of performing a sequence of m disjoint set operations (Union and Find) on n elements using BOTH Weighted Union and Collapsing Find?",
        "opts": [
            "O(m * log n)",
            "O(m * n)",
            "O(m * α(m, n)), where α is the extremely slow-growing Inverse Ackermann function",
            "O(m * sqrt(n))"
        ]
    },
    {
        "q": "For all practical computational values of n (even n up to 10^80, the estimated number of atoms in the observable universe), what is the maximum value of the Inverse Ackermann function α(n)?",
        "opts": [
            "At most 4 (or 5)",
            "Approximately 100",
            "log2(n)",
            "n / 2"
        ]
    },
    {
        "q": "A connected undirected graph G is formally defined as Bi-Connected if:",
        "opts": [
            "It contains an Eulerian circuit.",
            "It has no articulation points (cut-vertices), meaning the removal of any single vertex leaves the remaining graph connected.",
            "It is a bipartite graph with two equal partitions.",
            "Every vertex has an even degree."
        ]
    },
    {
        "q": "An Articulation Point (or Cut-Vertex) in a connected graph G is defined as a vertex whose deletion:",
        "opts": [
            "Leaves the graph unchanged.",
            "Increases the number of connected components in the remaining graph.",
            "Decreases the number of edges by exactly 1.",
            "Converts the graph into a complete graph."
        ]
    },
    {
        "q": "In a Depth-First Search (DFS) tree of a connected graph, under what condition is the ROOT of the DFS tree an articulation point?",
        "opts": [
            "If and only if it has at least one back edge.",
            "If and only if it has two or more children in the DFS tree.",
            "If and only if its low-point value equals its dfn value.",
            "The root of a DFS tree can never be an articulation point."
        ]
    },
    {
        "q": "In a Depth-First Search tree, a NON-ROOT vertex u is an articulation point if and only if there exists a child v of u such that:",
        "opts": [
            "low[v] < dfn[u]",
            "low[v] >= dfn[u]",
            "dfn[v] == dfn[u] + 1",
            "low[v] == low[u]"
        ]
    },
    {
        "q": "Which types of edges can exist in a Depth-First Search traversal of an UNDIRECTED connected graph?",
        "opts": [
            "Tree edges, Back edges, Forward edges, and Cross edges",
            "Tree edges and Back edges only (no forward or cross edges can exist)",
            "Tree edges and Cross edges only",
            "Forward edges and Cross edges only"
        ]
    }
]

FITB = [
    "In the array representation parent[1..n] of disjoint sets under the weighted union rule, if node r is the root of a set containing 7 elements, parent[r] stores the value ____________.",
    "The maximum height of a tree formed by performing Weighted Union on k elements is bounded by ____________.",
    "The optimization heuristic applied during a Find operation that redirects all intermediate nodes on the path to the root is called ____________.",
    "A connected graph with no cut-vertices is termed a ____________ graph.",
    "In an undirected DFS tree, a non-tree edge connecting a vertex to one of its ancestors is classified as a ____________ edge."
]

TF = [
    {
        "q": "A sequence of n - 1 Simple Union operations followed by m Simple Find operations can take O(m * n) time in the worst case.",
        "val": "True",
        "exp": "Simple Union can repeatedly attach elements in a straight line, creating a degenerate skewed tree of height n. Each subsequent Find traversing this chain takes O(n) time, yielding O(m * n) for m finds."
    },
    {
        "q": "The root of a Depth-First Search tree is an articulation point if and only if it has at least two children in the DFS tree.",
        "val": "True",
        "exp": "Because there are no cross edges in an undirected DFS tree, the subtrees rooted at distinct children of the root cannot have back edges connecting them; removing the root disconnects these subtrees."
    },
    {
        "q": "Applying Collapsing Find (path compression) alone without Weighted Union guarantees that every individual Find operation runs in O(1) worst-case time.",
        "val": "False",
        "exp": "An initial Find on an uncompressed skewed tree still requires O(n) time to traverse to the root before compressing the path. The speedup is amortized across a sequence of operations, not guaranteed per individual worst-case operation."
    },
    {
        "q": "In a bi-connected graph containing 3 or more vertices, there exist at least two internally vertex-disjoint paths between every pair of distinct vertices.",
        "val": "True",
        "exp": "By Whitney's Theorem (1932), a graph with >= 3 vertices is 2-connected (bi-connected) if and only if any two distinct vertices are connected by at least two internally disjoint paths."
    },
    {
        "q": "In an undirected graph, cross edges can connect vertices in two completely unrelated branches of a DFS tree.",
        "val": "False",
        "exp": "In an undirected graph, edges between unexplored vertices are explored during DFS. An edge between two branches would have been explored when the first vertex was visited, becoming a tree edge or back edge. Cross edges cannot exist."
    }
]

SHORT_QS = [
    "Define a Disjoint Set and state the three basic operations associated with it.",
    "Explain the array representation of disjoint sets where parent pointers are stored.",
    "What is Simple Union, and why does it lead to degenerate performance?",
    "State the Weighted Union rule (Union by Size) and explain how it bounds tree height.",
    "Explain the Collapsing Find operation (Path Compression) and its structural effect on trees.",
    "Define an Articulation Point and a Bi-Connected Graph with a simple example.",
    "State the formal DFS conditions for determining whether the root and a non-root vertex are articulation points.",
    "Define dfn[u] (Depth First Number) and low[u] (Low-point value) in graph connectivity analysis.",
    "Why do cross edges never appear in a Depth-First Search tree of an undirected graph?",
    "What is the amortized time complexity of m operations on n elements using both Weighted Union and Collapsing Find, and what does α(m, n) represent?"
]

LONG_QS = [
    "Provide a comprehensive architectural overview of the Disjoint Set (Union-Find) data structure. Explain the operations MakeSet, Find, and Union. Detail how sets are represented as rooted trees using an integer array parent[1..n], and discuss the significance of disjoint sets in dynamic equivalence relations and Kruskal's MST algorithm.",
    "Analyze the Simple Union and Simple Find algorithms in detail. Write their pseudocode. Demonstrate through a concrete example how a sequence of n - 1 Simple Union operations can construct a degenerate linear tree of depth n. Mathematically prove that the worst-case time complexity of m Simple Find operations on such a tree is O(m * n).",
    "Explain the Weighted Union (Union by Size / Rank) algorithm. Write its pseudocode and show how counts/ranks are encoded as negative integers at the root. State and formally prove the Height Lemma: 'If T is a tree with k nodes created by Weighted Union, then the height of T is at most floor(log2(k)) + 1'. Derive the time complexity of a sequence of n - 1 weighted unions and m simple finds.",
    "Describe the Collapsing Find (Path Compression) algorithm. Write its pseudocode. Illustrate with before-and-after tree diagrams how Collapsing Find transforms a deep tree during the search for an element. Explain the concept of the Inverse Ackermann function α(m, n) and discuss the amortized complexity O(m * α(m, n)) when combined with Weighted Union.",
    "Define Bi-Connected Graphs and Articulation Points (Cut-Vertices). Explain why bi-connectivity is an essential property for fault-tolerant communication and computer networks. Provide examples of a graph that is bi-connected, and a graph that contains multiple articulation points and bridges.",
    "State and rigorously prove the Depth-First Search (DFS) conditions for identifying Articulation Points: (a) The Root Condition: Root r is an articulation point <=> r has >= 2 children in the DFS tree; (b) The Non-Root Condition: Vertex u is an articulation point <=> u has a child v such that low[v] >= dfn[u]. Explain the biological and topological intuition behind low[v].",
    "Present the complete algorithm for Finding Bi-Connected Components (BCCs) of a connected graph. Explain how a stack of edges is maintained during DFS traversal. Detail the exact trigger condition for popping edges belonging to a biconnected component upon discovering an articulation point. State the overall time and space complexity.",
    "Provide the formal mathematical definition of the low-point value low[u]:\nlow[u] = min(dfn[u], min{dfn[w] | (u, w) is a back edge}, min{low[v] | v is a child of u}).\nExplain how low[u] is computed recursively in post-order during DFS traversal. Contrast low[u] with dfn[u] and explain what low[v] >= dfn[u] implies about alternative paths to ancestors.",
    "Provide a detailed comparative matrix of four disjoint-set implementation strategies: (1) Simple Union + Simple Find, (2) Weighted Union + Simple Find, (3) Simple Union + Collapsing Find, and (4) Weighted Union + Collapsing Find. Compare them across single-operation worst-case time, sequence amortized time, tree height bounds, and implementation overhead.",
    "Explain how the Disjoint Set Union-Find data structure is utilized in Kruskal's algorithm for finding a Minimum Spanning Tree (MST). Explain the cycle detection mechanism using Find operations, the edge inclusion mechanism using Union operations, and analyze the resulting overall time complexity O(E log E)."
]

ALGO_QS = [
    "Write the complete algorithms and structured pseudocode for SimpleUnion(i, j) and SimpleFind(i) using an array parent[1..n]. State the loop invariants and conditions for root identification.",
    "Write the complete algorithm and pseudocode for WeightedUnion(i, j) where tree sizes are maintained as negative values in parent[root]. Include root resolution, size comparison, parent redirection, and size accumulation logic.",
    "Write the complete algorithm and pseudocode for CollapsingFind(i) implementing full two-pass path compression. Explain each pass (root-finding pass and pointer-updating pass) in detail.",
    "Write the complete recursive algorithm and structured pseudocode for finding all Articulation Points in a connected undirected graph using Depth First Search. Include initialization of dfn[], low[], visited[], parent[], and discovery time counter.",
    "Write the complete algorithm and structured pseudocode for finding and outputting all Bi-Connected Components of an undirected graph G = (V, E) using a DFS edge stack."
]

NUM_QS = [
    "Given a universe of 8 elements U = {1, 2, 3, 4, 5, 6, 7, 8}, trace the following sequence of Simple Union operations:\nSimpleUnion(1, 2), SimpleUnion(3, 4), SimpleUnion(5, 6), SimpleUnion(7, 8), SimpleUnion(1, 3), SimpleUnion(5, 7), SimpleUnion(1, 5).\n(Assume SimpleUnion(i, j) sets parent[j] = i). Display the final parent array and draw the resulting tree.",
    "Given the same universe U = {1, 2, 3, 4, 5, 6, 7, 8}, trace the exact same sequence using Weighted Union (Union by Size, breaking ties by making the smaller numbered root the parent):\nWeightedUnion(1, 2), WeightedUnion(3, 4), WeightedUnion(5, 6), WeightedUnion(7, 8), WeightedUnion(1, 3), WeightedUnion(5, 7), WeightedUnion(1, 5).\nDisplay the parent array with negative size counts at each step, draw the final tree, and verify the maximum height.",
    "On the tree resulting from Problem 2, perform CollapsingFind(8). Trace the execution step-by-step: (a) Identify the path traversed to the root, (b) Show all parent pointer updates, (c) Display the parent array before and after, and (d) Draw the resulting flattened tree.",
    "Consider an undirected connected graph G with vertices V = {1, 2, 3, 4, 5, 6, 7, 8} and edges E = {(1, 2), (1, 3), (2, 3), (2, 4), (3, 5), (4, 5), (5, 6), (6, 7), (6, 8), (7, 8)}. Perform a Depth-First Search starting at vertex 1 (visiting neighbors in ascending order):\n(a) Draw the DFS tree and label tree edges and back edges.\n(b) Compute dfn[u] and low[u] for every vertex in tabular format.\n(c) Identify all articulation points using the formal root and non-root rules.",
    "For the graph in Problem 4, trace the execution of the Bi-Connected Components algorithm using an edge stack. Show the state of the stack as edges are pushed and popped, and list each biconnected component with its constituent edges."
]

MCQ_SOLUTIONS = [
    ("B", "Disjoint sets are standardly represented as inverted trees (directed trees pointing upward) stored in an array parent[1..n]. Each element stores its parent's index, and the root of each tree stores a special value representing the set."),
    ("B", "A root node has no parent. In standard algorithmic implementations (such as Horowitz and Sahni), parent[root] stores a non-positive integer. In Weighted Union, parent[root] stores -count, where count is the number of elements in the tree."),
    ("B", "Simple Union arbitrarily sets parent[j] = i without checking tree heights or sizes. An adversary can generate a sequence of unions that builds a degenerate linear tree of depth n (a linked list), degrading Find operations to O(n) worst-case time."),
    ("C", "With Simple Union, a tree of height n can be formed. Each subsequent Simple Find can traverse all n nodes. Thus, m Find operations on a tree of height n take O(m * n) time."),
    ("B", "The Weighted Union rule maintains balanced trees by ensuring that the root of the tree with fewer nodes is attached as a child to the root of the tree with more nodes. If sizes are equal, either root may be chosen."),
    ("C", "By induction, a tree of height h constructed via Weighted Union must contain at least 2^(h-1) nodes. Thus k >= 2^(h-1) => h - 1 <= log2(k) => h <= floor(log2(k)) + 1."),
    ("A", "Weighted Union guarantees that the maximum height of any tree with n nodes is O(log n). Each Find takes time proportional to tree height, O(log n). Thus, n - 1 unions take O(n) and m finds take O(m log n), yielding O(n + m log n)."),
    ("B", "Collapsing Find executes path compression: during Find(i), it traverses from i to root r, and then updates parent[k] = r for every node k on that path, flattening the tree and reducing future find times to O(1)."),
    ("C", "Robert Tarjan (1975) proved that combining Weighted Union (Union by Rank) with Collapsing Find (Path Compression) bounds the total time for m operations on n elements to O(m * α(m, n)), where α is the Inverse Ackermann function."),
    ("A", "The Ackermann function A(i, j) grows astronomically fast (A(4, 2) is a tower of powers of 2 with height 65536). Its inverse α(n) is the value of k such that A(k, 1) >= n. For all conceivable inputs up to 10^80, α(n) <= 4."),
    ("B", "A connected undirected graph is bi-connected (2-connected) if it has no articulation points. That is, the removal of any single vertex and its incident edges does not disconnect the graph."),
    ("B", "An articulation point (or cut-vertex) is a vertex whose deletion strictly increases the number of connected components of the graph (disconnecting an originally connected graph into two or more disjoint pieces)."),
    ("B", "In an undirected DFS tree, cross edges do not exist. Therefore, the subtrees of the root's children can only communicate with each other through the root. Thus, the root is an articulation point if and only if it has >= 2 children in the DFS tree."),
    ("B", "For a non-root vertex u, if a child v has low[v] >= dfn[u], it signifies that neither v nor any descendant of v in the DFS subtree has a back edge to any proper ancestor of u. Thus, deleting u completely isolates v and its descendants from the rest of the graph."),
    ("B", "In an undirected graph, whenever an edge (u, v) is encountered during DFS, if v is unvisited, it becomes a tree edge; if v is already visited and is not the direct parent, it connects back to an ancestor, becoming a back edge. Forward and cross edges cannot occur.")
]

FITB_SOLUTIONS = [
    "-7 (a negative number indicating the root status and containing the element count of 7).",
    "floor(log2(k)) + 1 (logarithmic height bound).",
    "Collapsing Find (or Path Compression).",
    "Bi-connected (or 2-connected).",
    "Back edge (connecting a descendant to an ancestor)."
]

TF_SOLUTIONS = [
    ("True", "If Simple Union attaches tree 1 to 2, 2 to 3, ..., it creates a linear chain of length n. Executing m Finds from the bottom leaf takes O(n) per find, resulting in O(m * n) total time."),
    ("True", "Since undirected DFS trees have no cross edges between separate child subtrees of the root, the only path between them passes through the root. If the root has >= 2 children, removing it disconnects those subtrees."),
    ("False", "The very first Find operation on an uncompressed chain of n nodes must traverse all n nodes to reach the root, which requires O(n) time. Path compression optimizes future finds, achieving amortized efficiency rather than O(1) single-operation worst case."),
    ("True", "By Whitney's Theorem, a graph is 2-vertex-connected (bi-connected) if and only if every pair of vertices is connected by at least two internally vertex-disjoint paths."),
    ("False", "In an undirected graph, an edge between two visited vertices always goes to an ancestor in the current recursion path (back edge). Cross edges between independent branches are structurally impossible in undirected DFS.")
]

SHORT_SOLUTIONS = [
    "A Disjoint Set data structure maintains a collection of non-overlapping, mutually exclusive subsets partitioning a universal set U. The three fundamental operations are: (1) MakeSet(x): Initializes a new set containing single element x; (2) Find(x): Traverses upward to return the unique representative (root) of the set containing x; (3) Union(x, y): Merges the set containing x with the set containing y into a single combined set.",
    "In the array representation, an integer array parent[1..n] is used. For each element i, parent[i] stores the index of its parent node in the tree. If i is the root of a tree (representing the set), parent[i] stores 0 or a negative integer (such as -count, where count is the number of nodes in that tree).",
    "Simple Union arbitrarily sets parent[j] = i (or parent[i] = j) without checking the heights or sizes of the trees being merged. This can produce degenerate skewed trees (linear chains) of height O(n), causing subsequent Find operations to degrade from O(log n) to O(n) time.",
    "The Weighted Union rule (Union by Size) specifies that when merging two sets with roots i and j, the root of the tree with fewer nodes is attached as a child to the root of the tree with more nodes. This guarantees that the height of a tree with k nodes never exceeds floor(log2(k)) + 1, ensuring Find operations take at most O(log n) time.",
    "Collapsing Find (Path Compression) is an optimization where, during the execution of Find(i), all nodes on the path from i up to the root are updated so that their parent pointers point directly to the root. This flattens the tree structure, reducing the path length for all future Find operations on those nodes to O(1).",
    "An Articulation Point (cut-vertex) is a vertex in a connected graph whose removal, along with its incident edges, increases the number of connected components. A Bi-Connected Graph is a connected graph that contains no articulation points; removing any single vertex leaves the remaining graph connected.",
    "In a DFS tree: (1) Root Condition: The root is an articulation point if and only if it has two or more children in the DFS tree. (2) Non-Root Condition: A non-root vertex u is an articulation point if and only if it has a child v such that low[v] >= dfn[u].",
    "dfn[u] (Depth First Number) is the discovery timestamp assigned to vertex u when it is first visited during DFS traversal. low[u] is the lowest dfn reachable from u by traversing zero or more tree edges followed by at most one back edge: low[u] = min(dfn[u], min{dfn[w] | (u, w) is back edge}, min{low[v] | v is child of u}).",
    "In an undirected graph, every edge incident to a vertex u must be explored when u is visited. If an edge leads to an unvisited vertex, it becomes a tree edge; if it leads to an already visited vertex, that vertex must be an ancestor on the current DFS path (a back edge). Thus, cross edges connecting independent branches cannot exist.",
    "The amortized time complexity of m operations on n elements using Weighted Union and Collapsing Find is O(m * α(m, n)). Here, α(m, n) is the Inverse Ackermann function, which grows so exceptionally slowly that α(m, n) <= 4 for all practically conceivable values of n, rendering the execution virtually linear."
]

LONG_SOLUTIONS = [
    """Architectural Overview of Disjoint Set Data Structure:

1. Foundational Concept:
A Disjoint Set data structure (Union-Find) maintains a dynamic partition of a universe U = {1, 2, ..., n} into mutually disjoint subsets S = {S1, S2, ..., Sk}.
Each set Si is identified by a unique representative element (the root of the set's tree).

2. Core Operations:
(a) MakeSet(x): Creates a singleton set {x}. parent[x] = -1. Time: O(1).
(b) Find(x): Follows parent pointers from x until reaching a root r (where parent[r] < 0), returning r.
(c) Union(x, y): Finds roots rx = Find(x) and ry = Find(y). If rx != ry, links one root under the other.

3. Array Representation:
An array parent[1..n] represents the forest of up-trees:
- If parent[i] > 0, parent[i] is the index of node i's parent.
- If parent[i] < 0, node i is the root of a set, and |parent[i]| represents the number of nodes in that set.

4. Major Applications:
- Dynamic Equivalence Relations: Determining connected components in streaming graphs.
- Kruskal's Minimum Spanning Tree Algorithm: Before adding an edge (u, v), Find(u) and Find(v) verify whether u and v belong to the same component (avoiding cycles). If distinct, Union(u, v) merges their components in almost linear time.""",

    """Analysis of Simple Union and Simple Find:

1. Algorithm Specification:
Algorithm SimpleUnion(i, j) {
    // Arbitrarily make i the parent of j
    parent[j] = i;
}

Algorithm SimpleFind(i) {
    while (parent[i] > 0) do
        i = parent[i];
    return i;
}

2. Degenerate Worst-Case Construction:
Consider universe U = {1, 2, 3, ..., n}:
Execute:
SimpleUnion(2, 1)  => parent[1] = 2 (tree: 1 -> 2)
SimpleUnion(3, 2)  => parent[2] = 3 (tree: 1 -> 2 -> 3)
SimpleUnion(4, 3)  => parent[3] = 4 (tree: 1 -> 2 -> 3 -> 4)
...
SimpleUnion(n, n-1) => parent[n-1] = n (tree: 1 -> 2 -> ... -> n).
This produces a degenerate tree of height n (a linear singly linked list).

3. Time Complexity Proof:
- Each union takes O(1) time; n - 1 unions take O(n) time.
- Now execute m Find(1) operations.
- Each Find(1) must traverse n - 1 parent pointers to reach root n: Cost per find = Θ(n).
- Total time for m finds = m * Θ(n) = Θ(m * n).
For m = n, total time is Θ(n^2), which is completely unacceptable for large datasets.""",

    """Weighted Union (Union by Size / Rank):

1. Algorithm Specification:
Algorithm WeightedUnion(i, j) {
    // i and j are distinct roots
    temp = parent[i] + parent[j]; // Total combined negative count
    if (parent[i] > parent[j]) then {
        // Tree i has fewer nodes (|parent[i]| < |parent[j]|)
        parent[i] = j;            // Make j the parent of i
        parent[j] = temp;         // Update node count at root j
    } else {
        // Tree j has fewer or equal nodes
        parent[j] = i;            // Make i the parent of j
        parent[i] = temp;         // Update node count at root i
    }
}

2. Height Lemma Proof:
Theorem: If T is a tree with k nodes created by Weighted Union, then Height(T) <= floor(log2(k)) + 1.
Proof by Induction on k:
- Base Case: For k = 1, Height(T) = 1. floor(log2(1)) + 1 = 0 + 1 = 1. True.
- Inductive Hypothesis: Assume the theorem holds for all trees with < k nodes.
- Inductive Step: Let T be formed by WeightedUnion(T1, T2) with sizes k1 and k2 (assume k1 <= k2, k1 + k2 = k).
T1 is attached under root of T2.
Height(T) = max(Height(T2), Height(T1) + 1).
Case (a): If Height(T) = Height(T2), then Height(T) <= floor(log2(k2)) + 1 <= floor(log2(k)) + 1 (since k2 < k).
Case (b): If Height(T) = Height(T1) + 1:
By induction, Height(T1) <= floor(log2(k1)) + 1.
Height(T) <= floor(log2(k1)) + 1 + 1 = floor(log2(k1)) + 2 = floor(log2(2*k1)) + 1.
Since k1 <= k2, 2*k1 <= k1 + k2 = k.
Thus Height(T) <= floor(log2(k)) + 1. Q.E.D.

3. Complexity:
Since tree height is at most O(log n), any Find takes O(log n).
Sequence of n - 1 unions and m finds takes O(n + m log n) time.""",

    """Collapsing Find (Path Compression):

1. Two-Pass Collapsing Find Pseudocode:
Algorithm CollapsingFind(i) {
    // Pass 1: Find the root r
    root = i;
    while (parent[root] > 0) do
        root = parent[root];
    // Pass 2: Compress the path from i to root
    curr = i;
    while (curr != root) do {
        next = parent[curr];
        parent[curr] = root;  // Point directly to root
        curr = next;
    }
    return root;
}

2. Structural Transformation:
Before CollapsingFind(8) on path 8 -> 7 -> 5 -> 3 -> 1:
Root is 1. Nodes 8, 7, 5, 3 form a chain of depth 5.
After CollapsingFind(8):
parent[8] = 1, parent[7] = 1, parent[5] = 1, parent[3] = 1.
All 4 nodes are now direct children of root 1.
Tree height drops dramatically to 2!

3. Inverse Ackermann Function α(m, n):
Tarjan proved that Weighted Union with Collapsing Find yields an amortized time of O(m * α(m, n)) for m operations on n elements.
The Ackermann function A(i, j) is defined as:
A(1, j) = 2^j for j >= 1
A(i, 1) = A(i - 1, 2) for i >= 2
A(i, j) = A(i - 1, A(i, j - 1)) for i >= 2, j >= 2.
α(m, n) = min{i >= 1 | A(i, floor(m/n)) > log2(n)}.
Since A(4, 1) = 2^(65536) (a number with > 19,000 digits), α(m, n) <= 4 for all universe sizes up to physical reality limits. Thus, the amortized cost per operation is effectively O(1).""",

    """Bi-Connected Graphs and Network Resilience:

1. Definitions:
- A connected undirected graph G = (V, E) is Bi-Connected if it has at least 3 vertices and contains no articulation points.
- An Articulation Point (cut-vertex) is a vertex v in V such that G - {v} has more connected components than G.
- A Bridge (cut-edge) is an edge e in E such that G - {e} has more connected components than G.

2. Network Significance:
In communication and computer networks:
- If a router corresponds to an articulation point, its physical failure partitions the entire network into isolated subnetworks.
- In a bi-connected network, by Whitney's theorem, there are at least two vertex-disjoint paths between any two routers.
- If any single router fails, traffic can immediately be rerouted along the alternate disjoint path without communication blackout.

3. Blocks (Bi-Connected Components):
A maximal bi-connected subgraph of G is called a block. Any connected graph G can be decomposed into a collection of blocks that overlap only at articulation points, forming a Block-Cutpoint Tree.""",

    """Formal DFS Articulation Point Theorem and Proof:

Theorem: Let G = (V, E) be a connected undirected graph, and let T be a DFS tree of G.
1. The root r of T is an articulation point of G if and only if r has two or more children in T.
2. A non-root vertex u of T is an articulation point of G if and only if u has a child v such that low[v] >= dfn[u].

Proof of Root Condition:
- (Sufficiency): Suppose r has children v1 and v2 (v1 != v2). In an undirected graph, all non-tree edges are back edges between ancestors and descendants. There are NO cross edges between the subtree rooted at v1 and the subtree rooted at v2. Thus, any path between a vertex in T(v1) and a vertex in T(v2) must pass through root r. Deleting r disconnects T(v1) from T(v2). Thus r is an articulation point.
- (Necessity): If r has only 1 child v, then all other vertices of G lie within T(v). Deleting r leaves T(v) connected. Hence r is not an articulation point.

Proof of Non-Root Condition:
- (Sufficiency): Let u be a non-root vertex with a child v such that low[v] >= dfn[u].
By definition, low[v] is the earliest discovery time reachable from T(v) using tree edges and at most one back edge.
If low[v] >= dfn[u], no back edge originating from v or its descendants reaches a proper ancestor of u (which would have dfn < dfn[u]).
Therefore, every path from any vertex in T(v) to the rest of the graph outside T(u) MUST pass through u. Removing u disconnects T(v) from the rest of G. Thus u is an articulation point.
- (Necessity): If for every child v, low[v] < dfn[u], then every child subtree has at least one back edge reaching a proper ancestor of u. Deleting u leaves all child subtrees connected to ancestors of u. Thus u is not an articulation point. Q.E.D.""",

    """Algorithm for Finding Bi-Connected Components (BCCs):

1. Stack-Based Mechanism:
During DFS traversal, whenever an edge (u, v) is traversed (whether tree edge or back edge), it is pushed onto a global edge stack S.
When a non-root vertex u has a child v such that low[v] >= dfn[u] (or when the root has a child), an articulation point has been identified:
- All edges on stack S down to and including edge (u, v) form one complete bi-connected component.
- The algorithm pops edges from S until (u, v) is popped, outputting that BCC.

2. Pseudocode:
Algorithm BiConnectedComponents(u, parent_u) {
    dfn[u] = low[u] = ++time;
    for each neighbor v of u do {
        if (v == parent_u) continue; // Skip edge to immediate parent
        if (dfn[v] > 0) { // Back edge
            low[u] = min(low[u], dfn[v]);
            if (dfn[v] < dfn[u])
                push (u, v) onto Stack S;
        } else { // Tree edge
            push (u, v) onto Stack S;
            BiConnectedComponents(v, u);
            low[u] = min(low[u], low[v]);
            if (low[v] >= dfn[u]) {
                // u is an articulation point! Pop edges of this BCC
                print "New Bi-Connected Component:";
                do {
                    pop (x, y) from Stack S;
                    print "(" + x + ", " + y + ")";
                } while (x != u or y != v);
            }
        }
    }
}

3. Time and Space Complexity:
Each vertex and each edge is visited a constant number of times. Each edge is pushed and popped exactly once.
Total Time Complexity: O(V + E).
Space Complexity: O(V) for dfn, low, visited arrays and O(E) for the edge stack.""",

    """Mathematical Formulation of low[u] and Recursive Post-Order Calculation:

1. Formal Definition:
low[u] is mathematically defined as:
low[u] = min {
    dfn[u],
    min { dfn[w] | (u, w) is a back edge from u to an ancestor w },
    min { low[v] | v is a child of u in the DFS tree }
}

2. Intuition:
- dfn[u] represents the discovery time of u itself.
- min{dfn[w]} represents the highest ancestor in the tree reachable directly from u via a back edge.
- min{low[v]} represents the highest ancestor reachable by any descendant in the subtree rooted at child v.
Hence, low[u] captures the earliest ancestor reachable from the subtree of u.

3. Recursive Computation (Post-Order):
- When u is first visited, initialize: low[u] = dfn[u] = ++time.
- For each neighbor v:
  - If v is already visited and v != parent[u], edge (u, v) is a back edge.
    Update: low[u] = min(low[u], dfn[v]).
  - If v is unvisited, edge (u, v) is a tree edge.
    Recurse on v.
    Upon return from DFS(v) (post-order): update low[u] = min(low[u], low[v]).
- This bottom-up post-order propagation ensures that low[v] is fully determined before u tests low[v] >= dfn[u].""",

    """Comparative Matrix of Disjoint-Set Implementations:

1. Simple Union + Simple Find:
- Single Union: O(1)
- Single Find: Worst-case O(n)
- Sequence of m operations: O(m * n)
- Max Tree Height: n
- Overhead: Minimal (1 array)
- Evaluation: Unacceptable for large datasets.

2. Weighted Union + Simple Find:
- Single Union: O(1)
- Single Find: Worst-case O(log n)
- Sequence of m operations: O(n + m log n)
- Max Tree Height: floor(log2 n) + 1
- Overhead: Low (encodes size as negative in parent array)
- Evaluation: Highly efficient, logarithmic guarantee.

3. Simple Union + Collapsing Find:
- Single Union: O(1)
- Single Find: Worst-case O(n) initial, then O(1)
- Sequence of m operations: O(m * log_{1 + m/n} n)
- Max Tree Height: Unbounded initially, flattened during finds
- Overhead: Low (two-pass find)
- Evaluation: Significantly better than simple, but lacks logarithmic height bound.

4. Weighted Union + Collapsing Find (Optimal):
- Single Union: O(1)
- Single Find: Amortized O(α(m, n))
- Sequence of m operations: O(m * α(m, n)) (virtually linear)
- Max Tree Height: <= 3 or 4 after compression
- Overhead: Minimal extra lines of code
- Evaluation: Gold standard; optimal for Kruskal's MST and Tarjan's offline LCA.""",

    """Application of Disjoint Sets in Kruskal's MST Algorithm:

1. Problem Context:
Given a connected, undirected, weighted graph G = (V, E), Kruskal's algorithm constructs a Minimum Spanning Tree (MST) by greedily adding the smallest weight edges that do not form a cycle.

2. Role of Union-Find:
- Initialization: For each vertex v in V, call MakeSet(v). Each vertex begins in its own component.
- Edge Evaluation: Sort all edges E by weight ascending.
- For each edge e = (u, v):
  root_u = Find(u);
  root_v = Find(v);
  if (root_u != root_v) {
      // u and v are in different connected components => No cycle formed!
      Add edge (u, v) to MST;
      WeightedUnion(root_u, root_v); // Merge components
  } else {
      // root_u == root_v => u and v already connected => Discard edge to prevent cycle!
  }

3. Complexity Breakdown:
- Sorting edges: O(E log E) = O(E log V).
- MakeSet: |V| operations => O(V).
- At most 2|E| Find operations and |V| - 1 Union operations.
- With Weighted Union and Path Compression, the 2E finds and V unions take O(E * α(E, V)) time.
- Total Time: O(E log E + E * α(E, V)) = O(E log E).
The Union-Find data structure makes cycle detection practically free compared to the cost of sorting edges!"""
]

ALGO_SOLUTIONS = [
    """Algorithm SimpleUnion(i, j)
// Input: Roots i and j of two disjoint sets
// Output: Set j merged under set i
1. parent[j] = i;

Algorithm SimpleFind(i)
// Input: Element i
// Output: Root of the set containing i
1. while (parent[i] > 0) do {
2.     i = parent[i];
3. }
4. return i;""",

    """Algorithm WeightedUnion(i, j)
// Input: Roots i and j of two disjoint sets (parent[i] < 0 and parent[j] < 0)
// Output: Merged set with root having updated node count
1. temp = parent[i] + parent[j];        // Combined negative count
2. if (parent[i] > parent[j]) then {    // Tree i has fewer nodes (|parent[i]| < |parent[j]|)
3.     parent[i] = j;                   // Make j parent of i
4.     parent[j] = temp;                // Update size at root j
5. } else {                             // Tree j has fewer or equal nodes
6.     parent[j] = i;                   // Make i parent of j
7.     parent[i] = temp;                // Update size at root i
8. }""",

    """Algorithm CollapsingFind(i)
// Input: Element i in universe U
// Output: Root of the set containing i, with all path nodes flattened
1. root = i;
2. while (parent[root] > 0) do {        // Pass 1: Find root
3.     root = parent[root];
4. }
5. curr = i;
6. while (curr != root) do {             // Pass 2: Path compression
7.     next_node = parent[curr];
8.     parent[curr] = root;             // Redirect pointer directly to root
9.     curr = next_node;
10. }
11. return root;""",

    """Algorithm FindArticulationPoints(u, parent_u)
// Input: Current vertex u, parent of u in DFS tree
// Output: Identifies all articulation points
1. visited[u] = true;
2. dfn[u] = low[u] = ++time;
3. children = 0;
4. for each neighbor v in Adj[u] do {
5.     if (v == parent_u) continue;     // Skip tree edge back to parent
6.     if (visited[v]) then {           // Back edge (u, v)
7.         low[u] = min(low[u], dfn[v]);
8.     } else {                         // Tree edge (u, v)
9.         children = children + 1;
10.        FindArticulationPoints(v, u);
11.        low[u] = min(low[u], low[v]);
12.        if (parent_u != 0 and low[v] >= dfn[u]) then
13.            is_articulation[u] = true; // Non-root rule
14.    }
15. }
16. if (parent_u == 0 and children >= 2) then
17.    is_articulation[u] = true;        // Root rule""",

    """Algorithm BiConnectedComponents(u, parent_u)
// Input: Vertex u, its parent
// Global Stack S stores edges of current DFS path
1. visited[u] = true;
2. dfn[u] = low[u] = ++time;
3. for each neighbor v in Adj[u] do {
4.     if (v == parent_u) continue;
5.     if (visited[v]) then {
6.         low[u] = min(low[u], dfn[v]);
7.         if (dfn[v] < dfn[u]) then
8.             push edge (u, v) onto Stack S;
9.     } else {
10.        push edge (u, v) onto Stack S;
11.        BiConnectedComponents(v, u);
12.        low[u] = min(low[u], low[v]);
13.        if (low[v] >= dfn[u]) then {
14.            print "Bi-Connected Component found:";
15.            repeat {
16.                pop edge (x, y) from Stack S;
17.                print "(" + x + ", " + y + ") ";
18.            } until (x == u and y == v);
19.            print newline;
20.        }
21.    }
22. }"""
]

NUM_SOLUTIONS = [
    """Problem 1 Solution: Trace Simple Union on U = {1..8}
Operations:
1. SimpleUnion(1, 2) => parent[2] = 1. Sets: {1, 2}, {3}, {4}, {5}, {6}, {7}, {8}.
2. SimpleUnion(3, 4) => parent[4] = 3. Sets: {1, 2}, {3, 4}, {5}, {6}, {7}, {8}.
3. SimpleUnion(5, 6) => parent[6] = 5. Sets: {1, 2}, {3, 4}, {5, 6}, {7}, {8}.
4. SimpleUnion(7, 8) => parent[8] = 7. Sets: {1, 2}, {3, 4}, {5, 6}, {7, 8}.
5. SimpleUnion(1, 3) => parent[3] = 1.
   Tree 1 now has children 2 and 3; node 3 has child 4.
   Set: {1, 2, 3, 4}.
6. SimpleUnion(5, 7) => parent[7] = 5.
   Tree 5 has children 6 and 7; node 7 has child 8.
   Set: {5, 6, 7, 8}.
7. SimpleUnion(1, 5) => parent[5] = 1.
   Tree 1 absorbs tree 5!

Final Parent Array:
Index:    1   2   3   4   5   6   7   8
parent:  -1   1   1   3   1   5   5   7
(where -1 denotes the root).

Tree Structure:
                [1] (Root)
             /   |   \\
           [2]  [3]  [5]
                 |   / \\
                [4] [6] [7]
                         |
                        [8]
Maximum Height of Tree = 4 (Path 1 -> 5 -> 7 -> 8).""",

    """Problem 2 Solution: Trace Weighted Union on U = {1..8}
Tie-breaking rule: If sizes are equal, smaller numbered root becomes parent.
Initial: parent[1..8] = [-1, -1, -1, -1, -1, -1, -1, -1].

Step 1: WeightedUnion(1, 2):
Size(1) = 1, Size(2) = 1 (equal). Make 1 parent of 2.
parent[2] = 1, parent[1] = -2.

Step 2: WeightedUnion(3, 4):
Size(3) = 1, Size(4) = 1. Make 3 parent of 4.
parent[4] = 3, parent[3] = -2.

Step 3: WeightedUnion(5, 6):
Size(5) = 1, Size(6) = 1. Make 5 parent of 6.
parent[6] = 5, parent[5] = -2.

Step 4: WeightedUnion(7, 8):
Size(7) = 1, Size(8) = 1. Make 7 parent of 8.
parent[8] = 7, parent[7] = -2.

Step 5: WeightedUnion(1, 3):
Size(1) = 2, Size(3) = 2 (equal). Make 1 parent of 3.
parent[3] = 1, parent[1] = -4.

Step 6: WeightedUnion(5, 7):
Size(5) = 2, Size(7) = 2 (equal). Make 5 parent of 7.
parent[7] = 5, parent[5] = -4.

Step 7: WeightedUnion(1, 5):
Size(1) = 4, Size(5) = 4 (equal). Make 1 parent of 5.
parent[5] = 1, parent[1] = -8.

Final Parent Array:
Index:    1   2   3   4   5   6   7   8
parent:  -8   1   1   3   1   5   5   7

Height Verification:
Height of Tree = 3 (Path 1 -> 5 -> 7 -> 8).
Formula check: floor(log2(8)) + 1 = 3 + 1 = 4.
Actual height 3 <= 4 (satisfies Weighted Union Height Lemma).""",

    """Problem 3 Solution: Trace CollapsingFind(8) on the Result of Problem 2
State before CollapsingFind(8):
parent array: [-8, 1, 1, 3, 1, 5, 5, 7].

Step 1: Pass 1 (Find Root):
- Start at node 8.
- parent[8] = 7 (traverse to 7).
- parent[7] = 5 (traverse to 5).
- parent[5] = 1 (traverse to 1).
- parent[1] = -8 < 0 (Root 1 reached!).
Path traversed: 8 -> 7 -> 5 -> 1.

Step 2: Pass 2 (Path Compression):
Redirect all traversed nodes directly to Root 1:
- parent[8] = 1
- parent[7] = 1
- parent[5] = 1 (already 1)

Parent Array After CollapsingFind(8):
Index:    1   2   3   4   5   6   7   8
parent:  -8   1   1   3   1   5   1   1

Tree Transformation:
Before: 8 was child of 7, 7 was child of 5, 5 was child of 1 (depth 4).
After: Nodes 8 and 7 are direct children of root 1!
New Tree:
                [1] (Root)
          /   /   |   \\   \\   \\
        [2] [3]  [5]  [7]  [8]
             |    |
            [4]  [6]
Height drops from 3 to 2! Future Find(8) or Find(7) executes in O(1) time.""",

    """Problem 4 Solution: Articulation Points on Graph G = (V, E)
V = {1..8}, E = {(1,2), (1,3), (2,3), (2,4), (3,5), (4,5), (5,6), (6,7), (6,8), (7,8)}.
DFS starting at vertex 1:

1. Traversal and dfn Assignment:
- Visit 1: dfn[1] = 1.
- Visit 2: dfn[2] = 2 (tree edge (1, 2)).
- From 2, visit 3: dfn[3] = 3 (tree edge (2, 3)).
- From 3, edge (3, 1) is already visited: back edge (3, 1).
- From 3, visit 5: dfn[5] = 4 (tree edge (3, 5)).
- From 5, visit 4: dfn[4] = 5 (tree edge (5, 4)).
- From 4, edge (4, 2) is already visited: back edge (4, 2).
- Backtrack to 5, visit 6: dfn[6] = 6 (tree edge (5, 6)).
- From 6, visit 7: dfn[7] = 7 (tree edge (6, 7)).
- From 7, visit 8: dfn[8] = 8 (tree edge (7, 8)).
- From 8, edge (8, 6) is already visited: back edge (8, 6).

2. Edge Classification:
- Tree Edges: (1, 2), (2, 3), (3, 5), (5, 4), (5, 6), (6, 7), (7, 8).
- Back Edges: (3, 1), (4, 2), (8, 6).

3. Tabular Calculation of dfn and low:
Node u | dfn[u] | Back Edges from u | Children v | low[v] values | low[u]
-------------------------------------------------------------------------
  8    |   8    | (8, 6) -> dfn=6   | none       | -             | min(8, 6) = 6
  7    |   7    | none              | 8          | low[8]=6      | min(7, 6) = 6
  6    |   6    | none              | 7          | low[7]=6      | min(6, 6) = 6
  4    |   5    | (4, 2) -> dfn=2   | none       | -             | min(5, 2) = 2
  5    |   4    | none              | 4, 6       | low[4]=2, low[6]=6 | min(4, 2, 6) = 2
  3    |   3    | (3, 1) -> dfn=1   | 5          | low[5]=2      | min(3, 1, 2) = 1
  2    |   2    | none              | 3          | low[3]=1      | min(2, 1) = 1
  1    |   1    | none              | 2          | low[2]=1      | min(1, 1) = 1

4. Identification of Articulation Points:
- Root 1: Has only 1 child (vertex 2) in DFS tree => NOT an articulation point.
- Vertex 2: Child 3 has low[3] = 1 < dfn[2] = 2 => NOT an articulation point.
- Vertex 3: Child 5 has low[5] = 2 < dfn[3] = 3 => NOT an articulation point.
- Vertex 4: Leaf node => NOT an articulation point.
- Vertex 5: Has children 4 and 6.
  For child 6: low[6] = 6 >= dfn[5] = 4 (Condition holds!).
  Hence, Vertex 5 IS an ARTICULATION POINT!
- Vertex 6: Child 7 has low[7] = 6 >= dfn[6] = 6 (Condition holds!).
  Hence, Vertex 6 IS an ARTICULATION POINT!
- Vertex 7, 8: low values equal 6, but no children triggering cut-vertex.

Result: The Articulation Points are Vertices 5 and 6.""",

    """Problem 5 Solution: Bi-Connected Components on the Graph from Problem 4
Tracing the Edge Stack during DFS:

Edges pushed onto stack:
Push (1, 2), Push (2, 3), Push (3, 1) [back], Push (3, 5), Push (5, 4), Push (4, 2) [back], Push (5, 6), Push (6, 7), Push (7, 8), Push (8, 6) [back].

Trigger 1: At vertex 6, after exploring child 7:
low[7] = 6 >= dfn[6] = 6.
Vertex 6 is an articulation point!
Pop edges until tree edge (6, 7) is popped:
Popped: (8, 6), (7, 8), (6, 7).
-> Bi-Connected Component 1: {(6, 7), (7, 8), (8, 6)} (Vertices {6, 7, 8} - a triangle).

Trigger 2: At vertex 5, after exploring child 6:
low[6] = 6 >= dfn[5] = 4.
Vertex 5 is an articulation point!
Pop edges until tree edge (5, 6) is popped:
Popped: (5, 6).
-> Bi-Connected Component 2: {(5, 6)} (Bridge edge between 5 and 6).

Trigger 3: At vertex 1 (root finish):
Pop remaining edges until stack is empty:
Popped: (4, 2), (5, 4), (3, 5), (3, 1), (2, 3), (1, 2).
-> Bi-Connected Component 3: {(1, 2), (2, 3), (3, 1), (2, 4), (4, 5), (3, 5)} (Vertices {1, 2, 3, 4, 5}).

Summary of Bi-Connected Components:
BCC 1: Edges {(6, 7), (7, 8), (6, 8)} on vertices {6, 7, 8}
BCC 2: Edge {(5, 6)} on vertices {5, 6} (Bridge)
BCC 3: Edges {(1, 2), (2, 3), (1, 3), (2, 4), (4, 5), (3, 5)} on vertices {1, 2, 3, 4, 5}
Articulation Points connecting these BCCs: Vertex 5 and Vertex 6."""
]
