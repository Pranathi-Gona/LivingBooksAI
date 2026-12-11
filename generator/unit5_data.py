"""
unit5_data.py - Unit V: Greedy Method
Test item data and complete model solutions for Unit V.
"""

TOPICS = [
    "General Method of Greedy Algorithms",
    "Greedy Choice Property & Optimal Substructure",
    "Applications of Greedy Method",
    "Job Sequencing with Deadlines",
    "Fractional Knapsack Problem",
    "Single Source Shortest Path Problem",
    "Dijkstra's Algorithm (Non-negative Weights)",
    "Bellman-Ford Algorithm (Negative Weights & Cycle Detection)",
    "Comparison: Dijkstra vs Bellman-Ford"
]

MCQS = [
    {
        "q": "What is the core foundational principle of the Greedy Method in algorithm design?",
        "opts": [
            "It searches the entire solution space using backtracking and branch-and-bound.",
            "It makes a sequence of choices, each of which is locally optimal at that moment, without ever reconsidering or backtracking on previous choices.",
            "It solves subproblems independently and combines them using dynamic programming memoization.",
            "It randomly shuffles inputs until a feasible solution is discovered."
        ]
    },
    {
        "q": "Which two essential properties MUST a problem exhibit for a Greedy algorithm to guarantee a globally optimal solution?",
        "opts": [
            "Associativity and Commutativity",
            "Greedy Choice Property and Optimal Substructure",
            "Overlapping Subproblems and Polynomial Reducibility",
            "Markov Property and Ergodicity"
        ]
    },
    {
        "q": "In the Fractional Knapsack Problem, what greedy criterion guarantees an optimal total profit?",
        "opts": [
            "Selecting items in descending order of their total profit (pi).",
            "Selecting items in ascending order of their weight (wi).",
            "Selecting items in descending order of their profit-to-weight ratio (pi / wi).",
            "Selecting items in ascending order of their profit-to-weight ratio."
        ]
    },
    {
        "q": "What is the time complexity of the standard Greedy algorithm for the Fractional Knapsack problem with n items?",
        "opts": [
            "O(n)",
            "O(n * log n), dominated by sorting the items by profit-to-weight ratio",
            "O(n^2)",
            "O(2^n)"
        ]
    },
    {
        "q": "Why does the Greedy strategy fail to guarantee an optimal solution for the 0/1 Knapsack problem while succeeding for Fractional Knapsack?",
        "opts": [
            "Because 0/1 Knapsack requires negative weights.",
            "Because items in 0/1 Knapsack cannot be divided; taking an item with high profit density may leave empty, unusable knapsack capacity, leading to suboptimal total profit.",
            "Because 0/1 Knapsack has no feasible solutions.",
            "Because Fractional Knapsack can only be solved using dynamic programming."
        ]
    },
    {
        "q": "In Job Sequencing with Deadlines (where each job requires 1 unit of time), where should an accepted job Ji with deadline di be scheduled to maximize total profit?",
        "opts": [
            "In the earliest possible available slot (time slot 1).",
            "In the latest possible available free slot t such that 1 <= t <= di.",
            "In time slot di + 1.",
            "Randomly in any available slot."
        ]
    },
    {
        "q": "What is the time complexity of the standard naive greedy Job Sequencing with Deadlines algorithm for n jobs with maximum deadline d?",
        "opts": [
            "O(n)",
            "O(n * log n + n * d)",
            "O(2^n)",
            "O(n * d^2)"
        ]
    },
    {
        "q": "What is the mandatory prerequisite condition for Dijkstra's Single-Source Shortest Path algorithm to function correctly?",
        "opts": [
            "The graph must be a Directed Acyclic Graph (DAG).",
            "All edge weights in the graph must be non-negative (w(e) >= 0).",
            "The graph must be unweighted.",
            "The graph must be bipartite."
        ]
    },
    {
        "q": "Why does Dijkstra's algorithm fail when applied to graphs containing negative edge weights?",
        "opts": [
            "It enters an infinite loop and crashes.",
            "Once a vertex is marked visited (added to set S), Dijkstra assumes its shortest path is permanently finalized; a subsequent negative edge can reveal a shorter path, which Dijkstra cannot revisit.",
            "Because priority queues cannot store negative numbers.",
            "Because negative weights invert the direction of directed edges."
        ]
    },
    {
        "q": "What is the time complexity of Dijkstra's algorithm on a graph with V vertices and E edges when implemented using a Binary Min-Heap?",
        "opts": [
            "O(V^2)",
            "O((V + E) * log V)",
            "O(V * E)",
            "O(V + E)"
        ]
    },
    {
        "q": "In shortest path algorithms, what is the 'Edge Relaxation' operation for directed edge (u, v) with weight w(u, v)?",
        "opts": [
            "If dist[v] > dist[u] + w(u, v), then update dist[v] = dist[u] + w(u, v) and parent[v] = u.",
            "If dist[v] < dist[u] + w(u, v), then update dist[v] = dist[u] - w(u, v).",
            "Setting dist[v] = 0 for all neighbors of u.",
            "Removing edge (u, v) from the graph if its weight exceeds 10."
        ]
    },
    {
        "q": "How many passes of edge relaxation does the Bellman-Ford algorithm execute across all |E| edges to compute single-source shortest paths?",
        "opts": [
            "Exactly |E| passes",
            "Exactly |V| - 1 passes",
            "Exactly 1 pass",
            "log2(|V|) passes"
        ]
    },
    {
        "q": "What is the time complexity of the Bellman-Ford algorithm on a graph with V vertices and E edges?",
        "opts": [
            "O(V + E)",
            "O(E * log V)",
            "O(V * E)",
            "O(V^3)"
        ]
    },
    {
        "q": "How does the Bellman-Ford algorithm detect the existence of a negative-weight cycle reachable from the source vertex?",
        "opts": [
            "If the source vertex distance becomes negative.",
            "If during an additional (|V|-th) pass, any edge (u, v) can still be relaxed (i.e., dist[v] > dist[u] + w(u, v)).",
            "If the total execution time exceeds O(V^2).",
            "If any vertex has an odd degree."
        ]
    },
    {
        "q": "Which algorithmic paradigm does the Bellman-Ford algorithm fundamentally belong to?",
        "opts": [
            "Greedy Method",
            "Dynamic Programming (with iterative relaxation)",
            "Divide and Conquer",
            "Branch and Bound"
        ]
    }
]

FITB = [
    "A problem exhibits the ____________ property if an optimal solution to the problem contains within it optimal solutions to its subproblems.",
    "In the Fractional Knapsack problem, items are sorted in strictly non-increasing order of their ____________.",
    "In Job Sequencing with Deadlines, an accepted job with deadline d is scheduled in the latest available slot to leave earlier slots open for jobs with ____________ deadlines.",
    "Dijkstra's algorithm is mathematically incapable of handling graphs that contain ____________ edge weights.",
    "The Bellman-Ford algorithm confirms the existence of a reachable negative-weight cycle if any distance can be strictly reduced during the ____________-th pass."
]

TF = [
    {
        "q": "The greedy strategy based on profit-to-weight ratio always yields an optimal solution for the 0/1 Knapsack problem.",
        "val": "False",
        "exp": "0/1 Knapsack requires discrete (all-or-nothing) item selection. Taking items by ratio can leave unfilled capacity that cannot be packed, causing the greedy method to produce suboptimal solutions. Dynamic programming is required."
    },
    {
        "q": "Dijkstra's algorithm can correctly determine single-source shortest paths in directed graphs with negative edge weights as long as there are no negative-weight cycles.",
        "val": "False",
        "exp": "Even without negative cycles, a negative edge can cause a shorter path to a previously finalized vertex to be discovered later, which Dijkstra's greedy visited-set mechanism cannot correct."
    },
    {
        "q": "The Bellman-Ford algorithm performs edge relaxation |V| - 1 times because any simple shortest path in a graph with |V| vertices contains at most |V| - 1 edges.",
        "val": "True",
        "exp": "A simple path without cycles on |V| vertices visits at most |V| distinct vertices and traverses at most |V| - 1 edges. Each pass of Bellman-Ford guarantees finding shortest paths of length at least k edges after pass k."
    },
    {
        "q": "In Job Sequencing with Deadlines, sorting jobs in ascending order of deadlines guarantees maximum total profit.",
        "val": "False",
        "exp": "Jobs must be sorted in descending order of profit (pi) to ensure that the highest-paying jobs are considered first."
    },
    {
        "q": "Both Dijkstra's algorithm and Bellman-Ford algorithm solve the Single-Source Shortest Path problem, but Bellman-Ford is more versatile because it supports negative edge weights.",
        "val": "True",
        "exp": "Bellman-Ford handles negative edge weights and detects negative cycles, but pays a performance penalty with O(V * E) time compared to Dijkstra's O((V + E) log V)."
    }
]

SHORT_QS = [
    "Define the Greedy Method and state its general control abstraction.",
    "Differentiate clearly between a Feasible Solution and an Optimal Solution in optimization problems.",
    "Why does the greedy choice based on profit density guarantee an optimal solution for Fractional Knapsack but fail for 0/1 Knapsack?",
    "In Job Sequencing with Deadlines, why is an accepted job scheduled in the latest available free slot rather than the earliest slot?",
    "Define the Single-Source Shortest Path problem and state the Triangle Inequality property.",
    "Explain the Edge Relaxation procedure Relax(u, v, w) used in shortest path algorithms.",
    "Why does Dijkstra's algorithm fail on graphs with negative edge weights? Provide a brief conceptual counterexample.",
    "Why does the Bellman-Ford algorithm perform edge relaxation exactly |V| - 1 times?",
    "How does the Bellman-Ford algorithm detect the presence of a negative-weight cycle?",
    "Compare Dijkstra's and Bellman-Ford algorithms in terms of time complexity, design paradigm, and edge weight constraints."
]

LONG_QS = [
    "Provide a comprehensive discussion of the Greedy Algorithm design paradigm. Formulate the general control abstraction Greedy(A, n). Explain the two foundational pillars of greedy algorithms: (1) The Greedy Choice Property, and (2) Optimal Substructure. Contrast the greedy approach with dynamic programming.",
    "Present an exhaustive analysis of the Fractional Knapsack Problem. Formulate the mathematical optimization model (objective function and constraints). Write the complete structured pseudocode. Rigorously prove the optimality of the greedy strategy using a mathematical exchange argument.",
    "Explain the Job Sequencing with Deadlines problem in detail. Formulate the problem statement where each job has a deadline di and profit pi. Describe the standard greedy algorithm and show how an array of time slots is utilized. Explain how the time complexity can be optimized from O(n^2) to O(n * α(n)) using the Disjoint Set Union (Union-Find) data structure.",
    "Explain the Single-Source Shortest Path (SSSP) problem. Discuss the Optimal Substructure of shortest paths and prove that any subpath of a shortest path is itself a shortest path. Explain the Upper-Bound Property and Convergence Property of edge relaxations.",
    "Provide a detailed treatment of Dijkstra's Algorithm for finding single-source shortest paths. Write the complete structured pseudocode using a Min-Heap. Provide a rigorous mathematical proof of correctness by induction on the size of the visited set S. Analyze its time complexity across three different priority queue implementations: (a) Simple Array, (b) Binary Min-Heap, and (c) Fibonacci Heap.",
    "Describe the Bellman-Ford Algorithm in detail. Explain its underlying dynamic programming recurrence. Write the complete structured pseudocode, including the initialization, the (|V| - 1) relaxation passes, and the |V|-th pass for negative cycle detection. Prove mathematically that if a graph contains no negative-weight cycles, the algorithm terminates with exact shortest path weights.",
    "Conduct an exhaustive comparative evaluation between Dijkstra's Algorithm and the Bellman-Ford Algorithm across eight dimensions: (1) Algorithmic paradigm, (2) Edge weight constraints, (3) Time complexity, (4) Space complexity, (5) Negative cycle detection capability, (6) Data structure requirements, (7) Suitability for dynamic graph updates, and (8) Real-world networking protocol adoption (OSPF vs RIP).",
    "Analyze the limitations of the Greedy Method. Identify three classic computational problems where intuitive greedy heuristics fail to yield optimal solutions: (1) The 0/1 Knapsack Problem, (2) The Coin Change Problem with arbitrary denominations, and (3) The Traveling Salesperson Problem (TSP). Provide counterexamples for each and discuss the concept of Approximation Ratios.",
    "Explain the real-world application of Shortest Path algorithms in computer network routing protocols. Contrast Link-State Routing Protocols (OSPF / IS-IS using Dijkstra) with Distance-Vector Routing Protocols (RIP / BGP using Bellman-Ford). Explain the 'Count-to-Infinity' problem in Distance-Vector routing and how split horizon and poison reverse mitigate it.",
    "Prove the Convergence Theorem for the Bellman-Ford Algorithm: Prove by induction on k that for any vertex v, after k passes of edge relaxation (for 1 <= k <= |V| - 1), dist[v] is less than or equal to the weight of any shortest path from source s to v that contains at most k edges."
]

ALGO_QS = [
    "Write the complete algorithm and structured pseudocode for the Fractional Knapsack Problem. Take arrays P[1..n], W[1..n], and knapsack capacity M as inputs. Return the total maximum profit earned and the fraction array x[1..n] of items taken.",
    "Write the complete algorithm and structured pseudocode for Job Sequencing with Deadlines. Given n jobs with profits P[1..n] and deadlines D[1..n], output the selected job sequence, the timeline slot assignment, and the total earned profit.",
    "Write the complete algorithm and pseudocode for Dijkstra's Algorithm using an adjacency list and a Binary Min-Heap priority queue. Maintain dist[], parent[], and inHeap[] arrays.",
    "Write the complete algorithm and pseudocode for the Bellman-Ford Algorithm on a directed graph with edge list E. Include the |V| - 1 relaxation passes and the final negative cycle detection check returning a boolean flag.",
    "Write the optimized algorithm and pseudocode for Job Sequencing with Deadlines using the Disjoint Set Union (DSU / Union-Find) data structure to find the latest available slot in almost O(n * α(d)) time."
]

NUM_QS = [
    "Solve the Fractional Knapsack Problem for a knapsack with total capacity W = 60 kg and the following 5 items:\nItem 1: Profit P1 = 30, Weight W1 = 5 kg\nItem 2: Profit P2 = 40, Weight W2 = 10 kg\nItem 3: Profit P3 = 45, Weight W3 = 15 kg\nItem 4: Profit P4 = 77, Weight W4 = 22 kg\nItem 5: Profit P5 = 90, Weight W5 = 25 kg\nCalculate the profit-to-weight ratio for each item, sort them, trace the greedy selection step-by-step showing remaining capacity and fractions taken, and calculate the total maximum profit.",
    "Solve the Job Sequencing with Deadlines problem for the following 7 jobs:\nJ1: Profit = 35, Deadline = 3\nJ2: Profit = 30, Deadline = 4\nJ3: Profit = 25, Deadline = 4\nJ4: Profit = 20, Deadline = 2\nJ5: Profit = 15, Deadline = 3\nJ6: Profit = 12, Deadline = 1\nJ7: Profit = 5,  Deadline = 2\nMaximum deadline d_max = 4. Trace the greedy allocation of time slots step-by-step. Show the final Gantt chart timeline [0-1, 1-2, 2-3, 3-4], list the selected jobs, and calculate the total earned profit.",
    "Trace Dijkstra's Algorithm on the directed weighted graph with vertices {1, 2, 3, 4, 5, 6} and edges:\n(1, 2): 4, (1, 3): 2, (2, 3): 1, (2, 4): 5, (3, 4): 8, (3, 5): 10, (4, 5): 2, (4, 6): 6, (5, 6): 2.\nSource vertex = 1.\nDisplay a complete tabular trace showing dist[], parent[], and the visited set S at each iteration. List the shortest path distances and the actual path sequences from source 1 to all other vertices.",
    "Trace the Bellman-Ford Algorithm on the directed graph with vertices {A, B, C, D, E} and directed edges:\n(A, B): -1, (A, C): 4, (B, C): 3, (B, D): 2, (B, E): 2, (D, B): 1, (D, C): 5, (E, D): -3.\nSource vertex = A.\nTrace the distance array dist[] after each of the |V| - 1 = 4 relaxation passes. Execute the 5th pass and determine whether the graph contains a negative-weight cycle reachable from source A.",
    "Demonstrate why Dijkstra's Algorithm fails on graphs with negative edge weights.\nConsider the directed graph with vertices {A, B, C} and edges: (A, B) = 5, (A, C) = 2, (C, B) = -4. Source vertex = A.\n(a) Trace Dijkstra's algorithm step-by-step and show the incorrect distance computed for vertex B.\n(b) Trace the Bellman-Ford algorithm on the exact same graph and show how it discovers the correct shortest path distance."
]

MCQ_SOLUTIONS = [
    ("B", "The Greedy Method builds a solution step-by-step by always making the choice that appears best (locally optimal) at that immediate moment, without ever backtracking or reversing prior choices."),
    ("B", "For a greedy algorithm to guarantee a globally optimal solution, the problem must satisfy two mathematical properties: (1) Greedy Choice Property (a globally optimal solution can be arrived at by making locally optimal choices), and (2) Optimal Substructure (an optimal solution to the problem contains optimal solutions to subproblems)."),
    ("C", "In Fractional Knapsack, items can be subdivided continuously. Maximizing the value density (profit-to-weight ratio pi / wi) ensures that each kilogram of knapsack capacity is utilized to achieve the maximum possible profit gain."),
    ("B", "Sorting n items by their profit-to-weight ratio takes O(n log n) time. The subsequent linear greedy packing loop takes O(n) time. Thus, the total time complexity is O(n log n)."),
    ("B", "In 0/1 Knapsack, items are indivisible (take all or nothing). A high-ratio item might occupy space in a way that leaves a gap too small for any other item, wasting capacity. Fractional knapsack allows filling any remaining gap with a fraction, guaranteeing optimality."),
    ("B", "Scheduling an accepted job Ji as late as possible (in the latest available slot t <= di) leaves earlier time slots free for jobs with stricter (earlier) deadlines, maximizing the total number of jobs that can be scheduled."),
    ("B", "Sorting n jobs by profit takes O(n log n). For each of the n jobs, searching backwards from di to 1 to find a free slot takes O(d) time, where d is the maximum deadline. Total time is O(n log n + n * d) = O(n^2) worst case."),
    ("B", "Dijkstra's algorithm assumes that edge weights are non-negative (w(e) >= 0). This ensures that path lengths monotonically increase as more edges are traversed, which is essential for the greedy choice property."),
    ("B", "Dijkstra finalizes a vertex u as soon as it is extracted from the priority queue (adding it to visited set S). If a negative edge appears later on an alternate path, it could reduce the distance to u, but Dijkstra cannot revisit finalized vertices, yielding incorrect distances."),
    ("B", "With a Binary Min-Heap, ExtractMin takes O(log V) per vertex (total O(V log V)) and DecreaseKey takes O(log V) per edge relaxation (total O(E log V)). Total time is O((V + E) log V)."),
    ("A", "The relaxation of edge (u, v) tests whether traversing through vertex u offers a shorter path to v than previously recorded: if dist[v] > dist[u] + w(u, v), we update dist[v] = dist[u] + w(u, v) and record parent[v] = u."),
    ("B", "Any simple path in a graph with |V| vertices can contain at most |V| - 1 edges. Since each pass of Bellman-Ford correctly resolves shortest paths of length up to k edges, exactly |V| - 1 passes are required to guarantee that all shortest paths are computed."),
    ("C", "In each of the |V| - 1 passes, the algorithm iterates over all |E| edges. Total time is (|V| - 1) * |E| = O(V * E)."),
    ("B", "If all shortest paths have been established after |V| - 1 passes, no distance can be reduced further. If an edge (u, v) can STILL be relaxed on the |V|-th pass, then a cycle of negative total weight exists and can be traversed indefinitely to decrease path cost to -infinity."),
    ("B", "Bellman-Ford is based on dynamic programming: it solves subproblems of shortest paths containing at most k edges, building iteratively from k = 1 to |V| - 1 via repeated edge relaxations.")
]

FITB_SOLUTIONS = [
    "Optimal substructure.",
    "Profit-to-weight ratio (pi / wi).",
    "Earlier (or smaller).",
    "Negative.",
    "|V|-th (or V-th)."
]

TF_SOLUTIONS = [
    ("False", "Greedy choice fails for 0/1 Knapsack because fractional parts cannot be taken. For instance, Knapsack W = 50 with Item 1 (v=60, w=10, ratio 6), Item 2 (v=100, w=20, ratio 5), Item 3 (v=120, w=30, ratio 4). Greedy picks items 1 and 2 (v=160, w=30), whereas optimal picks items 2 and 3 (v=220, w=50)."),
    ("False", "Even in graphs without negative cycles, a negative edge can cause Dijkstra's greedy visited-set assumption to fail, yielding incorrect shortest path estimates."),
    ("True", "A graph on |V| vertices has simple paths with at most |V| - 1 edges. Pass k calculates shortest paths using <= k edges. Thus, |V| - 1 passes are sufficient for all simple shortest paths."),
    ("False", "Jobs must be sorted in descending order of profit (pi) to prioritize high-value jobs. Sorting by deadline does not maximize revenue."),
    ("True", "Bellman-Ford supports negative edge weights and detects negative cycles in O(V * E) time, whereas Dijkstra requires non-negative weights but runs much faster in O((V + E) log V).")
]

SHORT_SOLUTIONS = [
    "The Greedy Method is an algorithmic design paradigm that solves optimization problems by making a sequence of locally optimal choices at each decision point, hoping to arrive at a global optimum. Control abstraction:\nAlgorithm Greedy(A, n) {\n    solution = empty;\n    for i = 1 to n do {\n        x = Select(A);\n        if Feasible(solution, x) then\n            solution = Union(solution, x);\n    }\n    return solution;\n}",
    "A Feasible Solution is any subset of inputs or configurations that satisfies all prescribed problem constraints (e.g., total weight <= knapsack capacity W). An Optimal Solution is a feasible solution that achieves the best possible objective function value (e.g., maximum profit or minimum cost).",
    "Fractional Knapsack permits dividing items into continuous fractions. Packing items strictly by profit density (pi / wi) guarantees that every unit of capacity is filled with the highest possible value. In 0/1 Knapsack, items are discrete; packing by ratio can leave empty capacity that cannot fit other whole items, wasting capacity.",
    "Scheduling an accepted job Ji in its latest allowable free slot (slot t <= di) preserves earlier time slots for other jobs that have earlier, tighter deadlines. Scheduling it earlier would unnecessarily block a slot needed by a less flexible job, reducing total schedule capacity.",
    "The Single-Source Shortest Path problem asks for the minimum weight path from a given source vertex s to every other vertex v in a weighted graph. The Triangle Inequality states that for any three vertices u, v, x: delta(s, v) <= delta(s, u) + w(u, v).",
    "Edge Relaxation tests whether passing through vertex u offers a shorter path to vertex v:\nAlgorithm Relax(u, v, w) {\n    if (dist[v] > dist[u] + w(u, v)) then {\n        dist[v] = dist[u] + w(u, v);\n        parent[v] = u;\n    }\n}",
    "Dijkstra assumes that once a vertex u is added to the finalized set S (ExtractMin), its distance dist[u] is permanent. If a negative weight edge exists elsewhere, an alternate path discovered later could reduce dist[u], but Dijkstra never re-evaluates finalized vertices, producing wrong distances.",
    "In a graph with |V| vertices, any shortest path that does not contain a cycle (a simple path) contains at most |V| - 1 edges. Because each pass of edge relaxation guarantees that paths with one additional edge are correctly minimized, |V| - 1 passes are sufficient to find all shortest simple paths.",
    "After |V| - 1 relaxation passes, all shortest simple paths are guaranteed to be found. The algorithm performs a |V|-th pass: if any edge (u, v) can STILL be relaxed (dist[v] > dist[u] + w(u, v)), then a negative weight cycle exists reachable from the source.",
    "Dijkstra: Greedy paradigm, requires non-negative edge weights w(e) >= 0, cannot detect negative cycles, runs in O((V + E) log V). Bellman-Ford: Dynamic programming paradigm, permits negative edge weights, detects negative cycles, runs in O(V * E)."
]

LONG_SOLUTIONS = [
    """Greedy Algorithm Paradigm: Concepts and Foundations:

1. Control Abstraction:
Algorithm Greedy(A, n) {
    solution = empty;
    for i = 1 to n do {
        x = Select(A);                  // Locally optimal choice
        if Feasible(solution, x) then   // Satisfies constraints
            solution = solution union {x};
    }
    return solution;
}

2. The Two Foundational Pillars:
(a) Greedy Choice Property:
A globally optimal solution can be assembled by making locally optimal (greedy) choices without consulting future subproblems or backtracking on past decisions.
(b) Optimal Substructure:
An optimal solution to the overall problem contains within it optimal solutions to its constituent subproblems. For example, if path P from s to t is a shortest path, then any subpath between intermediate vertices u and v on P is also a shortest path.

3. Contrast with Dynamic Programming:
- Dynamic Programming makes decisions based on the solutions to all previously evaluated subproblems (bottom-up or memoized), exploring all possible options before committing.
- Greedy algorithms make a irrevocable choice upfront and then solve the one remaining subproblem, without re-evaluating alternate choices.""",

    """Fractional Knapsack Problem and Optimality Proof:

1. Problem Formulation:
Given n items, each with profit pi > 0 and weight wi > 0, and a knapsack of capacity W > 0.
Maximize sum_{i=1}^n pi * xi
Subject to sum_{i=1}^n wi * xi <= W, where 0 <= xi <= 1 for all i = 1..n.

2. Greedy Strategy:
Sort items such that: p1/w1 >= p2/w2 >= ... >= pn/wn.
Iterate through sorted items:
- If wi <= remaining capacity, take xi = 1 (whole item).
- If wi > remaining capacity, take xi = remaining_capacity / wi (fraction), knapsack is full.
- Remaining items get xi = 0.

3. Proof of Optimality by Exchange Argument:
Let G = (x1, x2, ..., xn) be the greedy solution, and let O = (y1, y2, ..., yn) be an optimal solution.
If G = O, the greedy solution is trivially optimal.
Otherwise, let k be the first item index where xk != yk.
By greedy construction, xk > yk (since greedy takes as much of item k as possible before considering lower-ratio items).
Since O is optimal and xk > yk, there must exist some item j > k where yj > 0 (O took some of item j, which has ratio pj/wj <= pk/wk).
Construct a new solution O' from O by decreasing yj by delta_w / wj and increasing yk by delta_w / wk, where delta_w = min(wk*(xk - yk), wj*yj).
The change in total profit is:
Profit(O') - Profit(O) = delta_w * (pk/wk - pj/wj) >= 0 (since pk/wk >= pj/wj).
Since O was optimal, Profit(O') cannot exceed Profit(O), which implies Profit(O') = Profit(O).
Thus, O' is also optimal, but agrees with G on one more item than O did.
Repeating this exchange argument finite times transforms O into G without reducing profit, proving that G is optimal. Q.E.D.""",

    """Job Sequencing with Deadlines:

1. Problem Formulation:
Given n jobs J = {J1, J2, ..., Jn}. Each job Ji has a deadline di >= 1 and profit pi > 0. Each job requires 1 unit of time. Only one job can be executed at any time. A job yields profit pi if and only if it completes on or before deadline di.
Objective: Find a feasible schedule that maximizes total profit.

2. Standard Greedy Algorithm:
Step 1: Sort jobs in descending order of profit: p1 >= p2 >= ... >= pn.
Step 2: Find maximum deadline d_max = max(d1, d2, ..., dn). Initialize array slot[1..d_max] to empty (0).
Step 3: For each job Ji (from highest profit to lowest):
  Scan slots from t = min(d_max, di) down to 1:
  - If slot[t] is free: assign slot[t] = Ji, add pi to total profit, break.
  - If no slot in 1..di is free, reject job Ji.
Time Complexity: O(n log n) for sorting + O(n * d_max) for slot searching = O(n^2).

3. Optimization using Disjoint Set Union (DSU):
Let each time slot t belong to a disjoint set representing the latest available free slot <= t.
- Initialize: For t = 0 to d_max, MakeSet(t) with parent[t] = t.
- For each job Ji with deadline di:
  available_slot = Find(min(di, d_max));
  if (available_slot > 0) {
      assign job Ji to available_slot;
      Union(available_slot - 1, available_slot); // Point available slot to its predecessor
  }
Time Complexity: O(n log n) sorting + O(n * α(d_max)) slot allocations = O(n log n).""",

    """Single-Source Shortest Path and Optimal Substructure:

1. Problem Statement:
Given a weighted directed graph G = (V, E) with weight function w: E -> R and a source vertex s in V.
Find the shortest path weight delta(s, v) and the actual path from s to every vertex v in V.

2. Theorem: Optimal Substructure of Shortest Paths:
Any subpath of a shortest path is itself a shortest path.
Proof by Contradiction (Cut-and-Paste):
Let P_sv be a shortest path from s to v, and let P_uv be a subpath of P_sv connecting intermediate vertices u and v.
Path P_sv can be decomposed into: s -(P_su)-> u -(P_uv)-> v.
The weight is w(P_sv) = w(P_su) + w(P_uv).
Suppose for contradiction that P_uv is NOT a shortest path from u to v. Then there exists some alternate path P'_uv such that w(P'_uv) < w(P_uv).
Construct path P'_sv = s -(P_su)-> u -(P'_uv)-> v.
Then w(P'_sv) = w(P_su) + w(P'_uv) < w(P_su) + w(P_uv) = w(P_sv).
This contradicts the premise that P_sv was a shortest path from s to v.
Hence, subpath P_uv must be a shortest path. Q.E.D.

3. Triangle Inequality:
For all vertices u, v, x: delta(s, v) <= delta(s, u) + w(u, v).""",

    """Dijkstra's Algorithm and Proof of Correctness:

1. Algorithm Specification:
Algorithm Dijkstra(G, w, s) {
    for each vertex v in V do {
        dist[v] = infinity;
        parent[v] = null;
    }
    dist[s] = 0;
    MinHeap Q = BuildHeapWithAllVertices();
    while (not IsEmpty(Q)) do {
        u = ExtractMin(Q); // Finalizes shortest distance to u
        for each neighbor v in Adj[u] do {
            if (dist[v] > dist[u] + w(u, v)) then {
                dist[v] = dist[u] + w(u, v);
                parent[v] = u;
                DecreaseKey(Q, v, dist[v]);
            }
        }
    }
}

2. Proof of Correctness (Induction on Finalized Set S):
Theorem: When vertex u is added to S (extracted from Q), dist[u] = delta(s, u).
Proof by Induction:
- Base Case: For the first vertex extracted, u = s, dist[s] = 0 = delta(s, s). Holds.
- Inductive Hypothesis: Assume dist[x] = delta(s, x) for all vertices x in S.
- Inductive Step: Let u be the next vertex extracted from Q (u in V - S).
Suppose for contradiction that dist[u] > delta(s, u).
Then there must exist a true shortest path P from s to u with w(P) < dist[u].
Since s in S and u in V - S, path P must exit S through some edge (x, y) where x in S and y in V - S.
By inductive hypothesis, dist[x] = delta(s, x).
Since x in S, edge (x, y) was relaxed when x was extracted, so dist[y] <= dist[x] + w(x, y) = delta(s, y).
Since all edge weights are non-negative and y precedes u on path P:
delta(s, y) <= delta(s, u).
Thus: dist[y] <= delta(s, y) <= delta(s, u) < dist[u].
=> dist[y] < dist[u].
However, Dijkstra extracts the vertex with minimum dist value in Q.
Since y in V - S and dist[y] < dist[u], Dijkstra should have extracted y instead of u, a direct contradiction!
Therefore, dist[u] = delta(s, u). Q.E.D.""",

    """The Bellman-Ford Algorithm and Negative Cycle Detection:

1. Algorithm Specification:
Algorithm BellmanFord(G, w, s) {
    // Step 1: Initialize
    for each vertex v in V do {
        dist[v] = infinity;
        parent[v] = null;
    }
    dist[s] = 0;

    // Step 2: Relax all edges |V| - 1 times
    for i = 1 to |V| - 1 do {
        for each edge (u, v) in E do {
            if (dist[u] != infinity and dist[v] > dist[u] + w(u, v)) then {
                dist[v] = dist[u] + w(u, v);
                parent[v] = u;
            }
        }
    }

    // Step 3: Check for Negative-Weight Cycles (|V|-th pass)
    for each edge (u, v) in E do {
        if (dist[u] != infinity and dist[v] > dist[u] + w(u, v)) then
            return false; // Negative-weight cycle detected!
    }
    return true; // No negative cycles, dist[] is optimal
}

2. Negative Cycle Detection Proof:
Suppose graph G contains a negative-weight cycle C = (v0, v1, ..., vk, v0) reachable from s:
sum_{i=1}^k w(v_{i-1}, v_i) + w(vk, v0) < 0.
Assume for contradiction that Bellman-Ford terminates and no edge on cycle C can be relaxed:
dist[v1] <= dist[v0] + w(v0, v1)
dist[v2] <= dist[v1] + w(v1, v2)
...
dist[v0] <= dist[vk] + w(vk, v0).
Summing these k inequalities across the entire cycle:
sum_{i=0}^k dist[vi] <= sum_{i=0}^k dist[vi] + sum_{e in C} w(e).
Subtracting sum dist[vi] from both sides:
0 <= sum_{e in C} w(e).
This directly contradicts that C is a negative cycle (sum w(e) < 0).
Therefore, at least one edge in cycle C MUST violate the inequality and trigger relaxation on the |V|-th pass! Q.E.D.""",

    """Comprehensive Comparison: Dijkstra vs Bellman-Ford:

1. Algorithmic Paradigm:
- Dijkstra: Greedy Method (local minimum selection per step).
- Bellman-Ford: Dynamic Programming (iterative edge relaxation).

2. Edge Weight Constraints:
- Dijkstra: Strictly non-negative weights (w(e) >= 0). Fails with negative edges.
- Bellman-Ford: Handles arbitrary edge weights (positive, zero, or negative).

3. Negative Cycle Detection:
- Dijkstra: Incapable of detecting negative cycles.
- Bellman-Ford: Explicitly detects and reports reachable negative cycles.

4. Time Complexity:
- Dijkstra: O((V + E) log V) with Min-Heap, or O(V^2) with array.
- Bellman-Ford: O(V * E). Significantly slower on dense graphs.

5. Space Complexity:
- Dijkstra: O(V) for dist, parent, priority queue.
- Bellman-Ford: O(V) for dist, parent.

6. Network Protocol Implementations:
- Dijkstra is used in Link-State Protocols (OSPF, IS-IS) where routers have global topological maps.
- Bellman-Ford is used in Distance-Vector Protocols (RIP) where routers exchange distance tables with direct neighbors.""",

    """Limitations of Greedy Algorithms and Counterexamples:

1. 0/1 Knapsack Problem:
- Knapsack capacity W = 50.
- Item 1: v1 = 60, w1 = 10 (ratio 6)
- Item 2: v2 = 100, w2 = 20 (ratio 5)
- Item 3: v3 = 120, w3 = 30 (ratio 4)
- Greedy Choice: Picks Item 1 and Item 2. Total weight = 30, Total Profit = 160.
- Optimal Choice: Picks Item 2 and Item 3. Total weight = 50, Total Profit = 220.
Greedy produces an inferior solution because discrete packaging leaves 20 kg empty.

2. Coin Change Problem with Arbitrary Denominations:
- Denominations: {1, 3, 4}. Target change: 6.
- Greedy Choice: Picks largest coin 4, then two 1s (4 + 1 + 1) => 3 coins.
- Optimal Choice: Two 3s (3 + 3) => 2 coins.
Greedy fails because the coin system is not canonical.

3. Traveling Salesperson Problem (TSP):
- Nearest Neighbor heuristic: Always visit the closest unvisited city.
- Fails catastrophically: can be forced to traverse an extremely expensive edge at the final step to return to the start, resulting in unbounded error ratios.""",

    """Shortest Path Applications in Network Routing Protocols:

1. Link-State Routing (OSPF - Open Shortest Path First):
- Based on Dijkstra's Algorithm.
- Each router floods Link State Advertisements (LSAs) containing the state and cost of its direct interfaces to all routers in the autonomous system.
- Every router constructs an identical global topological map of the entire network.
- Each router independently runs Dijkstra's algorithm with itself as the source vertex, calculating the shortest path tree to all network subnets.
- Converges rapidly and has zero risk of routing loops.

2. Distance-Vector Routing (RIP - Routing Information Protocol):
- Based on the Bellman-Ford Algorithm.
- Routers maintain a distance vector: an array of (Destination, Metric, Next-Hop).
- Every 30 seconds, routers send their complete routing table to immediate physical neighbors.
- Neighbors execute the Bellman-Ford relaxation formula: dist[dest] = min(dist[dest], cost_to_neighbor + neighbor_dist[dest]).

3. Count-to-Infinity Problem:
- In Distance-Vector routing, if a link fails, neighbors incrementally update distances in small increments (e.g., metric increases 1, 2, 3, ... up to 16 = infinity).
- Mitigations: Split Horizon (do not advertise a route back out the interface it was learned from) and Poison Reverse (advertise cost infinity back to the source).""",

    """Proof of the Bellman-Ford Convergence Theorem:

Theorem: Let G = (V, E) be a weighted directed graph with no negative-weight cycles reachable from source s.
For each vertex v in V, let delta(s, v) be the shortest path weight from s to v.
Then after k passes of the Bellman-Ford relaxation loop (1 <= k <= |V| - 1), dist[v] <= w(P) for any path P from s to v consisting of at most k edges.
In particular, after |V| - 1 passes, dist[v] = delta(s, v) for all v in V.

Proof by Mathematical Induction on k:
- Base Case: For k = 0 (before loop), dist[s] = 0 = delta(s, s). For all v != s, dist[v] = infinity. Holds trivially for paths of 0 edges.
- Inductive Hypothesis: Assume that after k - 1 passes, for every vertex u, dist[u] <= weight of any path from s to u containing at most k - 1 edges.
- Inductive Step: Consider pass k. Let P = (v0, v1, ..., vk) be a shortest path from s = v0 to vk containing at most k edges.
Path P consists of subpath P' from s to vk-1 (having at most k - 1 edges) followed by edge (vk-1, vk).
By the inductive hypothesis, after pass k - 1:
dist[vk-1] <= w(P').
During pass k, edge (vk-1, vk) is examined and relaxed:
dist[vk] <= dist[vk-1] + w(vk-1, vk) <= w(P') + w(vk-1, vk) = w(P).
Thus, after pass k, dist[vk] is at most the weight of any shortest path with <= k edges.
Since any simple path in G contains at most |V| - 1 edges, after |V| - 1 passes, dist[v] <= delta(s, v).
By Upper-Bound Property, dist[v] >= delta(s, v) always.
Therefore, dist[v] = delta(s, v) for all v in V. Q.E.D."""
]

ALGO_SOLUTIONS = [
    """Algorithm FractionalKnapsack(P, W, M, n)
// Input: Profit array P[1..n], Weight array W[1..n], Knapsack Capacity M, item count n
// Output: Maximum profit earned, and fraction array x[1..n]
1. for i = 1 to n do {
2.     ratio[i] = P[i] / W[i];
3.     x[i] = 0.0;
4. }
5. Sort items in non-increasing order of ratio (P[i] / W[i]);
6. remaining_capacity = M;
7. total_profit = 0.0;
8. for i = 1 to n do {
9.     if (W[i] <= remaining_capacity) then {
10.        x[i] = 1.0;
11.        total_profit = total_profit + P[i];
12.        remaining_capacity = remaining_capacity - W[i];
13.    } else {
14.        x[i] = remaining_capacity / W[i];
15.        total_profit = total_profit + (x[i] * P[i]);
16.        remaining_capacity = 0;
17.        break; // Knapsack full
18.    }
19. }
20. return (total_profit, x);""",

    """Algorithm JobSequencing(P, D, n)
// Input: Profits P[1..n], Deadlines D[1..n], Job count n
// Output: Optimal schedule slot[] and total profit
1. Sort jobs such that P[1] >= P[2] >= ... >= P[n];
2. d_max = max(D[1], D[2], ..., D[n]);
3. for t = 1 to d_max do
4.     slot[t] = 0; // All slots initially empty
5. total_profit = 0;
6. for i = 1 to n do {
7.     // Find latest available slot <= D[i]
8.     for t = min(d_max, D[i]) down to 1 do {
9.         if (slot[t] == 0) then {
10.            slot[t] = i; // Assign job i to slot t
11.            total_profit = total_profit + P[i];
12.            break;
13.        }
14.    }
15. }
16. return (slot, total_profit);""",

    """Algorithm Dijkstra(Adj, w, s, V)
// Input: Adjacency list Adj[], weight function w, source s, vertex count V
// Output: Shortest distance array dist[], predecessor array parent[]
1. for u = 1 to V do {
2.     dist[u] = infinity;
3.     parent[u] = null;
4. }
5. dist[s] = 0;
6. PriorityQueue Q = CreateMinHeap();
7. Insert(Q, s, 0);
8. while (not IsEmpty(Q)) do {
9.     u = ExtractMin(Q);
10.    for each neighbor v in Adj[u] do {
11.        if (dist[v] > dist[u] + w(u, v)) then {
12.            dist[v] = dist[u] + w(u, v);
13.            parent[v] = u;
14.            if (Contains(Q, v)) then
15.                DecreaseKey(Q, v, dist[v]);
16.            else
17.                Insert(Q, v, dist[v]);
18.        }
19.    }
20. }
21. return (dist, parent);""",

    """Algorithm BellmanFord(Edges, w, s, V, E)
// Input: Edge list Edges, weight function w, source s, |V|, |E|
// Output: true with dist[] if no negative cycles; false otherwise
1. for u = 1 to V do {
2.     dist[u] = infinity;
3.     parent[u] = null;
4. }
5. dist[s] = 0;
6. // Pass 1 to V - 1
7. for i = 1 to V - 1 do {
8.     for each edge (u, v) in Edges do {
9.         if (dist[u] != infinity and dist[v] > dist[u] + w(u, v)) then {
10.            dist[v] = dist[u] + w(u, v);
11.            parent[v] = u;
12.        }
13.    }
14. }
15. // Pass V: Negative cycle check
16. for each edge (u, v) in Edges do {
17.    if (dist[u] != infinity and dist[v] > dist[u] + w(u, v)) then
18.        return false; // Reachable negative-weight cycle detected!
19. }
20. return true;""",

    """Algorithm FastJobSequencingDSU(P, D, n)
// Fast Job Sequencing using Disjoint Set Union
1. Sort jobs by profit descending: P[1] >= P[2] >= ... >= P[n];
2. d_max = max(D[1..n]);
3. for t = 0 to d_max do
4.     parent[t] = t; // Each slot is its own set representative
5. total_profit = 0;
6. for i = 1 to n do {
7.     avail_slot = Find(min(d_max, D[i]));
8.     if (avail_slot > 0) then {
9.         slot[avail_slot] = i;
10.        total_profit = total_profit + P[i];
11.        // Union available slot with the slot before it
12.        parent[avail_slot] = Find(avail_slot - 1);
13.    }
14. }
15. return (slot, total_profit);"""
]

NUM_SOLUTIONS = [
    """Problem 1 Solution: Fractional Knapsack Trace (Capacity W = 60 kg)
Given Items:
Item 1: P1 = 30, W1 = 5
Item 2: P2 = 40, W2 = 10
Item 3: P3 = 45, W3 = 15
Item 4: P4 = 77, W4 = 22
Item 5: P5 = 90, W5 = 25

Step 1: Compute Profit-to-Weight Ratios (pi / wi):
- Item 1: 30 / 5 = 6.00
- Item 2: 40 / 10 = 4.00
- Item 3: 45 / 15 = 3.00
- Item 4: 77 / 22 = 3.50
- Item 5: 90 / 25 = 3.60

Step 2: Sort Items by Ratio Descending:
Rank 1: Item 1 (Ratio = 6.00, P = 30, W = 5)
Rank 2: Item 2 (Ratio = 4.00, P = 40, W = 10)
Rank 3: Item 5 (Ratio = 3.60, P = 90, W = 25)
Rank 4: Item 4 (Ratio = 3.50, P = 77, W = 22)
Rank 5: Item 3 (Ratio = 3.00, P = 45, W = 15)

Step 3: Greedy Selection:
- Capacity remaining = 60 kg, Total profit = 0.
- Select Item 1: W1 = 5 <= 60. Take x1 = 1.0.
  Remaining = 60 - 5 = 55 kg. Profit = 0 + 30 = 30.
- Select Item 2: W2 = 10 <= 55. Take x2 = 1.0.
  Remaining = 55 - 10 = 45 kg. Profit = 30 + 40 = 70.
- Select Item 5: W5 = 25 <= 45. Take x5 = 1.0.
  Remaining = 45 - 25 = 20 kg. Profit = 70 + 90 = 160.
- Select Item 4: W4 = 22 > 20 (cannot take whole item!).
  Take fraction x4 = remaining / W4 = 20 / 22 = 10 / 11 approx 0.909.
  Profit added = (20 / 22) * 77 = 20 * 3.5 = 70.
  Remaining = 0 kg. Profit = 160 + 70 = 230.
- Item 3: Remaining capacity = 0. Take x3 = 0.0.

Final Fractions:
x1 = 1.0, x2 = 1.0, x3 = 0.0, x4 = 10/11 (0.909), x5 = 1.0.
Total Maximum Profit = 30 + 40 + 90 + 70 = 230.""",

    """Problem 2 Solution: Job Sequencing with Deadlines Trace
Given Jobs:
J1: P = 35, D = 3
J2: P = 30, D = 4
J3: P = 25, D = 4
J4: P = 20, D = 2
J5: P = 15, D = 3
J6: P = 12, D = 1
J7: P = 5,  D = 2
Max Deadline d_max = 4. Slots available: [Slot 1, Slot 2, Slot 3, Slot 4].

Jobs already sorted by profit descending:
J1 (35), J2 (30), J3 (25), J4 (20), J5 (15), J6 (12), J7 (5).

Greedy Allocation Step-by-Step:
1. Job J1 (P=35, D=3):
   Scan from slot 3 down to 1. Slot 3 is free.
   Assign J1 to Slot 3. Slots: [_, _, J1, _]. Profit = 35.

2. Job J2 (P=30, D=4):
   Scan from slot 4 down to 1. Slot 4 is free.
   Assign J2 to Slot 4. Slots: [_, _, J1, J2]. Profit = 35 + 30 = 65.

3. Job J3 (P=25, D=4):
   Scan from slot 4 down: Slot 4 busy (J2), Slot 3 busy (J1). Slot 2 is free!
   Assign J3 to Slot 2. Slots: [_, J3, J1, J2]. Profit = 65 + 25 = 90.

4. Job J4 (P=20, D=2):
   Scan from slot 2 down: Slot 2 busy (J3). Slot 1 is free!
   Assign J4 to Slot 1. Slots: [J4, J3, J1, J2]. Profit = 90 + 20 = 110.

5. Job J5 (P=15, D=3):
   Scan from slot 3 down: Slots 3, 2, 1 all occupied. Rejected!

6. Job J6 (P=12, D=1):
   Slot 1 occupied. Rejected!

7. Job J7 (P=5, D=2):
   Slots 2, 1 occupied. Rejected!

Final Gantt Chart Timeline:
Time [0 - 1]: Job J4 (Profit 20)
Time [1 - 2]: Job J3 (Profit 25)
Time [2 - 3]: Job J1 (Profit 35)
Time [3 - 4]: Job J2 (Profit 30)

Total Maximum Profit Earned = 20 + 25 + 35 + 30 = 110.
Selected Jobs: {J1, J2, J3, J4}.""",

    """Problem 3 Solution: Dijkstra's Algorithm Trace on Directed Graph
Vertices V = {1, 2, 3, 4, 5, 6}. Source = 1.
Edges: (1,2):4, (1,3):2, (2,3):1, (2,4):5, (3,4):8, (3,5):10, (4,5):2, (4,6):6, (5,6):2.

Initialization:
dist = [1:0, 2:inf, 3:inf, 4:inf, 5:inf, 6:inf], parent = [all null], S = empty.

- Iteration 1:
  ExtractMin -> vertex 1 (dist 0). S = {1}.
  Neighbors of 1:
  v = 2: dist[2] > 0 + 4 => dist[2] = 4, parent[2] = 1.
  v = 3: dist[3] > 0 + 2 => dist[3] = 2, parent[3] = 1.
  dist array: [1:0, 2:4, 3:2, 4:inf, 5:inf, 6:inf].

- Iteration 2:
  ExtractMin -> vertex 3 (dist 2). S = {1, 3}.
  Neighbors of 3:
  v = 4: dist[4] > 2 + 8 => dist[4] = 10, parent[4] = 3.
  v = 5: dist[5] > 2 + 10 => dist[5] = 12, parent[5] = 3.
  dist array: [1:0, 2:4, 3:2, 4:10, 5:12, 6:inf].

- Iteration 3:
  ExtractMin -> vertex 2 (dist 4). S = {1, 3, 2}.
  Neighbors of 2:
  v = 3: already in S.
  v = 4: dist[4] (10) > 4 + 5 = 9 => dist[4] = 9, parent[4] = 2.
  dist array: [1:0, 2:4, 3:2, 4:9, 5:12, 6:inf].

- Iteration 4:
  ExtractMin -> vertex 4 (dist 9). S = {1, 3, 2, 4}.
  Neighbors of 4:
  v = 5: dist[5] (12) > 9 + 2 = 11 => dist[5] = 11, parent[5] = 4.
  v = 6: dist[6] (inf) > 9 + 6 = 15 => dist[6] = 15, parent[6] = 4.
  dist array: [1:0, 2:4, 3:2, 4:9, 5:11, 6:15].

- Iteration 5:
  ExtractMin -> vertex 5 (dist 11). S = {1, 3, 2, 4, 5}.
  Neighbors of 5:
  v = 6: dist[6] (15) > 11 + 2 = 13 => dist[6] = 13, parent[6] = 5.
  dist array: [1:0, 2:4, 3:2, 4:9, 5:11, 6:13].

- Iteration 6:
  ExtractMin -> vertex 6 (dist 13). S = {1, 2, 3, 4, 5, 6}. Done!

Summary of Shortest Paths from Source 1:
- To 1: Distance = 0, Path = [1]
- To 2: Distance = 4, Path = 1 -> 2
- To 3: Distance = 2, Path = 1 -> 3
- To 4: Distance = 9, Path = 1 -> 2 -> 4
- To 5: Distance = 11, Path = 1 -> 2 -> 4 -> 5
- To 6: Distance = 13, Path = 1 -> 2 -> 4 -> 5 -> 6""",

    """Problem 4 Solution: Bellman-Ford Algorithm Trace with Negative Weights
Vertices: {A, B, C, D, E}. |V| = 5. Passes required = |V| - 1 = 4.
Edges: (A,B):-1, (A,C):4, (B,C):3, (B,D):2, (B,E):2, (D,B):1, (D,C):5, (E,D):-3.
Source = A.

Initialization:
dist[A] = 0, dist[B] = inf, dist[C] = inf, dist[D] = inf, dist[E] = inf.

Pass 1:
- Relax (A, B) [-1]: dist[B] = 0 + (-1) = -1.
- Relax (A, C) [4]: dist[C] = 0 + 4 = 4.
- Relax (B, C) [3]: dist[C] = min(4, -1 + 3) = 2.
- Relax (B, D) [2]: dist[D] = -1 + 2 = 1.
- Relax (B, E) [2]: dist[E] = -1 + 2 = 1.
- Relax (E, D) [-3]: dist[D] = min(1, 1 + (-3)) = -2.
End of Pass 1: dist = [A:0, B:-1, C:2, D:-2, E:1].

Pass 2:
- Relax (D, B) [1]: dist[B] = min(-1, -2 + 1) = -1 (unchanged).
- Relax (B, C) [3]: dist[C] = min(2, -1 + 3) = 2.
- Relax (E, D) [-3]: dist[D] = min(-2, 1 + (-3)) = -2.
End of Pass 2: dist = [A:0, B:-1, C:2, D:-2, E:1] (no distances changed!).

Passes 3 and 4:
Since no distances changed during Pass 2, passes 3 and 4 produce identical results:
dist = [A:0, B:-1, C:2, D:-2, E:1].

Pass 5 (Negative Cycle Verification):
Test all edges:
- (A, B): -1 > 0 + (-1) => False.
- (A, C): 2 > 0 + 4 => False.
- (B, C): 2 > -1 + 3 = 2 => False.
- (B, D): -2 > -1 + 2 = 1 => False.
- (B, E): 1 > -1 + 2 = 1 => False.
- (D, B): -1 > -2 + 1 = -1 => False.
- (D, C): 2 > -2 + 5 = 3 => False.
- (E, D): -2 > 1 + (-3) = -2 => False.
No edge can be relaxed on the 5th pass!
Conclusion: The graph contains NO negative-weight cycles reachable from A.
Final Shortest Distances:
A: 0, B: -1, C: 2, D: -2, E: 1.""",

    """Problem 5 Solution: Failure of Dijkstra vs Bellman-Ford on Negative Weights
Graph: Vertices {A, B, C}. Edges: (A, B) = 5, (A, C) = 2, (C, B) = -4. Source = A.

(a) Tracing Dijkstra's Algorithm:
1. Init: dist[A] = 0, dist[B] = inf, dist[C] = inf. S = empty.
2. Step 1: ExtractMin -> A (dist 0). S = {A}.
   Relax (A, B): dist[B] = 5.
   Relax (A, C): dist[C] = 2.
3. Step 2: ExtractMin -> C (dist 2 < 5). S = {A, C}.
   Relax (C, B): dist[B] = min(5, 2 + (-4)) = min(5, -2) = -2.
4. Step 3: ExtractMin -> B (dist -2). S = {A, C, B}.
In this particular small triangle, C happened to be extracted before B, so the negative edge was seen.

NOW CONSIDER A SLIGHT VARIATION WHERE DIJKSTRA SYSTEMATICALLY FAILS:
Edges: (A, B) = 1, (A, C) = 5, (C, B) = -10. Source = A.
1. Init: dist = [A:0, B:inf, C:inf].
2. Step 1: ExtractMin -> A (0). S = {A}.
   Relax (A, B): dist[B] = 1.
   Relax (A, C): dist[C] = 5.
3. Step 2: ExtractMin -> B (dist 1 < 5).
   Vertex B is ADDED TO S (FINALIZED!) with dist[B] = 1.
4. Step 3: ExtractMin -> C (dist 5). S = {A, B, C}.
   Edge (C, B) has weight -10.
   Path via C gives: dist[C] + w(C, B) = 5 + (-10) = -5.
   True shortest path to B is A -> C -> B with weight -5.
   BUT Dijkstra already finalized B with distance 1 in Step 2!
   Because B is in S, Dijkstra never updates dist[B].
   DIJKSTRA INCORRECTLY REPORTS dist[B] = 1 (Error: Should be -5!).

(b) Tracing Bellman-Ford on (A, B) = 1, (A, C) = 5, (C, B) = -10:
Init: dist[A] = 0, dist[B] = inf, dist[C] = inf.
Pass 1:
- Relax (A, B): dist[B] = 1.
- Relax (A, C): dist[C] = 5.
- Relax (C, B): dist[B] = min(1, 5 + (-10)) = -5.
Pass 2:
- No changes.
BELLMAN-FORD CORRECTLY REPORTS dist[B] = -5.
This conclusively demonstrates why Dijkstra's greedy finalization fails on negative edge weights, while Bellman-Ford succeeds.""",
]
