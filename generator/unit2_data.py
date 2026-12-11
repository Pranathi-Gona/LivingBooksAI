"""
unit2_data.py - Unit II: Divide and Conquer
Test item data and complete model solutions for Unit II.
"""

TOPICS = [
    "General Method of Divide and Conquer",
    "Applications of Divide and Conquer",
    "Binary Search (Iterative & Recursive)",
    "Quick Sort (Partitioning, Analysis & Pivot Selection)",
    "Merge Sort (2-Way Merging & Analysis)",
    "Min-Max Finding via Divide and Conquer",
    "Strassen's Matrix Multiplication",
    "Worst-Case & Best-Case Complexity Derivations"
]

MCQS = [
    {
        "q": "The Divide-and-Conquer algorithmic paradigm consists of which three fundamental sequential phases?",
        "opts": [
            "Partition, Sort, and Scan",
            "Divide the instance, Conquer the subproblems recursively, and Combine the subproblem solutions",
            "Greedy Choice, Feasibility Check, and Solution Extraction",
            "State Formulation, Memoization, and Backtracking"
        ]
    },
    {
        "q": "What is the mandatory prerequisite condition for applying Binary Search to an array?",
        "opts": [
            "The array size must be a power of 2.",
            "The elements of the array must be distinct with no duplicates.",
            "The elements in the array must be arranged in sorted (monotonic) order.",
            "The array must be represented as a doubly linked list."
        ]
    },
    {
        "q": "What is the best-case time complexity of Binary Search, and when does it occur?",
        "opts": [
            "O(log n), when the target is at the first index.",
            "O(1), when the target element matches the element at the initial midpoint.",
            "O(n), when the target element is absent from the array.",
            "O(sqrt(n)), when the array size is odd."
        ]
    },
    {
        "q": "For an array of n elements, what is the maximum number of key comparisons required by Binary Search in the worst case?",
        "opts": [
            "n",
            "ceil(n / 2)",
            "floor(log2(n)) + 1",
            "log2(n) - 1"
        ]
    },
    {
        "q": "What is the primary role of the Partition procedure in the Quick Sort algorithm?",
        "opts": [
            "To split the array into two halves of strictly equal length.",
            "To sort the entire array in a single recursive pass.",
            "To position the selected pivot element at its correct sorted position such that all elements to its left are <= pivot and all elements to its right are >= pivot.",
            "To merge two independently sorted subarrays into a combined sorted array."
        ]
    },
    {
        "q": "What is the worst-case time complexity of standard Quick Sort, and under what condition does it typically manifest?",
        "opts": [
            "O(n log n), when the pivot divides the array into equal halves.",
            "O(n^2), when the input array is already sorted or reverse-sorted and the first or last element is chosen as pivot.",
            "O(n), when all elements are identical.",
            "O(n^3), when the array contains negative numbers."
        ]
    },
    {
        "q": "What is the best-case and average-case time complexity of Quick Sort?",
        "opts": [
            "O(n)",
            "O(n log n)",
            "O(n^2)",
            "O(log n)"
        ]
    },
    {
        "q": "What is the time complexity of Merge Sort in the Best, Worst, and Average cases?",
        "opts": [
            "Best: O(n), Worst: O(n^2), Average: O(n log n)",
            "Best: O(n log n), Worst: O(n log n), Average: O(n log n)",
            "Best: O(1), Worst: O(n log n), Average: O(n log n)",
            "Best: O(n log n), Worst: O(n^2), Average: O(n log n)"
        ]
    },
    {
        "q": "What is the auxiliary space complexity of standard 2-way Merge Sort when sorting an array of size n?",
        "opts": [
            "O(1) in-place auxiliary space",
            "O(log n) call stack space only",
            "O(n) auxiliary space due to the temporary merge buffer",
            "O(n^2) space for storing subarrays"
        ]
    },
    {
        "q": "Which of the following statements correctly distinguishes Merge Sort from standard Quick Sort?",
        "opts": [
            "Merge Sort is in-place, whereas Quick Sort requires O(n) auxiliary memory.",
            "Merge Sort is an unstable sort, whereas Quick Sort is always stable.",
            "Merge Sort is a stable sorting algorithm, whereas standard Quick Sort is unstable.",
            "Merge Sort has a worst-case time complexity of O(n^2), whereas Quick Sort is O(n log n)."
        ]
    },
    {
        "q": "Which pivot selection strategy effectively prevents Quick Sort from degrading to O(n^2) on pre-sorted input data?",
        "opts": [
            "Always choosing the first element A[low].",
            "Always choosing the last element A[high].",
            "Median-of-Three pivot selection (median of first, middle, and last elements) or Randomized Pivot selection.",
            "Choosing the element with the minimum numeric value."
        ]
    },
    {
        "q": "When merging two sorted subarrays of sizes p and q into a single sorted array of size p + q, what is the MAXIMUM number of key comparisons required?",
        "opts": [
            "p * q",
            "p + q - 1",
            "min(p, q)",
            "(p + q) / 2"
        ]
    },
    {
        "q": "In the Divide-and-Conquer approach for finding both the Minimum and Maximum elements in an array of size n (where n is a power of 2), how many element comparisons are required?",
        "opts": [
            "2n - 2",
            "(3n / 2) - 2",
            "n - 1",
            "n log2(n)"
        ]
    },
    {
        "q": "Strassen's matrix multiplication reduces the time complexity of multiplying two n x n matrices from standard O(n^3) to approximately:",
        "opts": [
            "O(n^2)",
            "O(n^2.807)",
            "O(n log n)",
            "O(n^3.2)"
        ]
    },
    {
        "q": "In a Binary Search comparison tree for an array of n elements, the number of internal nodes and external nodes (unsuccessful search outcomes) are respectively:",
        "opts": [
            "n and n",
            "n and n + 1",
            "n - 1 and n",
            "2n and 2n + 1"
        ]
    }
]

FITB = [
    "The Divide-and-Conquer strategy partitions a problem into subproblems, solves them recursively, and finally ____________ the individual solutions into a solution for the original problem.",
    "For a sorted array containing n = 1024 elements, the maximum number of key comparisons performed by Binary Search in the worst case is ____________.",
    "In the Quick Sort algorithm, the element around which the array is partitioned into lower and higher subarrays is termed the ____________.",
    "The auxiliary space complexity required by standard recursive Merge Sort to sort an array of n elements is ____________.",
    "In a Binary Search comparison tree representing n elements, the total number of external failure nodes representing unsuccessful search ranges is ____________."
]

TF = [
    {
        "q": "Quick Sort has a worst-case time complexity of O(n log n) regardless of the initial permutation of the array elements.",
        "val": "False",
        "exp": "Standard Quick Sort degrades to O(n^2) when the array is already sorted or reverse-sorted and the first or last element is chosen as pivot, causing a completely skewed partition (sizes 0 and n - 1)."
    },
    {
        "q": "Merge Sort is a stable sorting algorithm because it preserves the relative original order of elements that have identical key values.",
        "val": "True",
        "exp": "During the merge step, when A[i] == A[j], the element from the left subarray is systematically copied first (using '<='), preserving relative ordering."
    },
    {
        "q": "Binary Search can be directly implemented on a singly linked list with n nodes to achieve O(log n) time complexity.",
        "val": "False",
        "exp": "Binary Search requires constant-time O(1) random access to locate the midpoint. In a singly linked list, reaching the middle node requires sequential traversal taking O(n) time, making overall search time O(n)."
    },
    {
        "q": "Finding both the minimum and maximum of an array of size n using Divide-and-Conquer requires (3n/2) - 2 comparisons (for even n), which is strictly fewer than the 2n - 2 comparisons required by the naive linear approach.",
        "val": "True",
        "exp": "The divide-and-conquer recurrence T(n) = 2T(n/2) + 2 with T(2) = 1 yields exactly (3n/2) - 2 comparisons, saving 25% of comparisons over naive linear scanning."
    },
    {
        "q": "Quick Sort is classified as an out-of-place sorting algorithm because it requires an auxiliary array of size O(n) to perform partitioning.",
        "val": "False",
        "exp": "Quick Sort is an in-place sorting algorithm because partitioning is performed directly within the original array using pointer swaps, requiring only O(log n) auxiliary call stack space."
    }
]

SHORT_QS = [
    "Explain the general control abstraction of the Divide and Conquer strategy.",
    "Why does Binary Search fail to achieve O(log n) time complexity on a singly linked list?",
    "Describe the function and significance of the 'pivot' element in Quick Sort.",
    "State the recurrence relations for the best-case and worst-case performance of Quick Sort, along with their solutions.",
    "How does the Median-of-Three pivot selection heuristic mitigate the worst-case degradation of Quick Sort?",
    "Differentiate between internal nodes and external nodes in a Binary Search comparison tree.",
    "Why is Merge Sort preferred over Quick Sort for sorting linked lists and external files stored on secondary storage?",
    "What is the maximum number of element comparisons required to merge two sorted arrays of lengths p and q? Give an example where this maximum is reached.",
    "Explain why standard Quick Sort is an unstable sorting algorithm using a concrete example.",
    "State the recurrence relation for the Divide-and-Conquer Min-Max finding algorithm and give its exact comparison count."
]

LONG_QS = [
    "Explain the Divide and Conquer algorithmic paradigm. Formulate the general recurrence relation T(n) = a*T(n/b) + f(n) and discuss the role of small subproblem thresholds. Provide three notable real-world algorithmic applications of Divide and Conquer.",
    "Provide a comprehensive treatment of Binary Search. Write both the iterative and recursive pseudocode algorithms. Construct the decision comparison tree for an array of size n = 7, define internal and external path lengths, and derive the average successful search length.",
    "Present an exhaustive analysis of the Quick Sort algorithm. Explain Hoare's partitioning scheme and Lomuto's partitioning scheme with pseudocode. Trace Hoare's partitioning on an unsorted array, explain why worst-case O(n^2) occurs, and mathematically derive its average-case time complexity O(n log n).",
    "Describe the Merge Sort algorithm in detail. Provide structured pseudocode for the recursive MergeSort and the 2-Way Merge procedure. Formulate and solve its recurrence relation using the recursion tree method, and formally prove why Merge Sort is stable and requires O(n) auxiliary space.",
    "Conduct an in-depth comparative analysis between Quick Sort and Merge Sort across eight academic dimensions: (1) Time Complexity (Best, Average, Worst), (2) Auxiliary Space Complexity, (3) Sorting Stability, (4) In-Place Property, (5) Cache Locality and Performance, (6) Suitability for Linked Lists, (7) Worst-case triggers, and (8) Adaptability to parallelization.",
    "Explain the Divide-and-Conquer algorithm for finding the Maximum and Minimum elements of an array. Write the complete pseudocode, formulate the recurrence relation T(n) = 2T(n/2) + 2, solve it for n being a power of 2, and contrast its comparison efficiency against the naive linear scan.",
    "Explain Strassen's Matrix Multiplication algorithm. Compare its mathematical formulation against standard matrix multiplication. Present the 7 product formulas (P1 through P7) and 4 quadrant combination equations. Derive its recurrence relation and prove that its time complexity is O(n^2.807).",
    "Describe the Randomized Quick Sort algorithm. Explain how random pivot selection eliminates sensitivity to pre-sorted inputs. Formulate the expected time complexity and prove mathematically that the expected running time is O(n log n) for any arbitrary input permutation.",
    "Explain the concept of External Sorting using Multi-Way Merge Sort. Describe the two phases of external sorting: Run Generation (using internal sorting) and Multi-Way Merging. Explain how input and output memory buffers are managed to sort datasets larger than main memory.",
    "Analyze the effect of unbalanced partitioning in Quick Sort. Prove mathematically that even if the partition always produces an extremely unbalanced 99-to-1 split (i.e., subproblems of size 0.01n and 0.99n), the overall time complexity remains O(n log n)."
]

ALGO_QS = [
    "Write the complete algorithm and structured pseudocode for Quick Sort, including Hoare's Partition procedure. Clearly specify all loop invariants, boundary pointer movements, and the final pivot index return.",
    "Write the complete algorithm and structured pseudocode for recursive 2-Way Merge Sort, including the detailed Merge(A, low, mid, high) subroutine with auxiliary array allocation and copy-back logic.",
    "Write the Divide-and-Conquer algorithm MaxMin(A, low, high, max, min) that finds both the maximum and minimum elements in array A. Include base cases for 1 element and 2 elements, recursive splitting, and combination logic.",
    "Write the iterative algorithm and pseudocode for Binary Search on a sorted array A[1..n] searching for target x. Include index computations, termination conditions, and return values for successful and unsuccessful search.",
    "Write the algorithm and pseudocode for Randomized Partition and Randomized Quick Sort. Explain how a uniformly chosen random index is swapped with the pivot candidate before standard partitioning."
]

NUM_QS = [
    "Trace Quick Sort step-by-step on the array A = [44, 75, 23, 43, 55, 12, 64, 77, 33] using the first element of each subarray as the pivot. Show the state of the array after each partitioning step and draw the full recursion tree.",
    "Trace Merge Sort step-by-step on the array A = [38, 27, 43, 3, 9, 82, 10]. Draw the complete recursion tree showing all divide steps, and display the exact state of each subarray during every merge step.",
    "Trace Binary Search on the sorted array A = [11, 22, 33, 44, 55, 66, 77, 88, 99]:\n(a) Search for successful target x = 77. Show values of low, high, mid, and A[mid] for each iteration.\n(b) Search for unsuccessful target x = 25. Show values of low, high, mid, and termination condition.",
    "Apply the Divide-and-Conquer Min-Max algorithm to find the maximum and minimum of array A = [22, 13, -5, -8, 15, 60, 17, 31]. Show the complete recursion tree, indicate the comparisons performed at each node, and verify that the total number of comparisons equals (3n/2) - 2 = 10.",
    "Demonstrate the worst-case behavior of standard Quick Sort on the already sorted array A = [10, 20, 30, 40, 50] using the first element as the pivot. Show the subproblem sizes at each recursive level, calculate the exact number of comparisons made, and verify that T(n) = n(n - 1) / 2 = 10 comparisons."
]

MCQ_SOLUTIONS = [
    ("B", "Divide and Conquer is defined by three steps: (1) Divide the instance into smaller subproblems; (2) Conquer the subproblems by solving them recursively (or directly if sufficiently small); (3) Combine the subproblem solutions into the solution for the original problem."),
    ("C", "Binary Search requires that the elements be arranged in sorted order (ascending or descending) so that comparing the target with the midpoint allows discarding half of the search space."),
    ("B", "The best case occurs when the search target matches the element at the very first midpoint computed (mid = (low + high)/2), requiring exactly 1 comparison, so time is O(1)."),
    ("C", "In each unsuccessful step, the search range is halved: n, n/2, n/4, ..., 1. The maximum number of comparisons is the height of the binary decision tree: floor(log2(n)) + 1."),
    ("C", "The Partition algorithm selects a pivot element and rearranges the array in-place such that all elements <= pivot precede it, all elements >= pivot follow it, and the pivot is fixed in its final sorted index."),
    ("B", "When the array is already sorted or reverse-sorted and the first or last element is chosen as pivot, partition splits the array into sizes 0 and n - 1. The recurrence becomes T(n) = T(n - 1) + O(n), which solves to O(n^2)."),
    ("B", "When the pivot divides the array into roughly equal halves at each step, T(n) = 2T(n/2) + O(n) = O(n log n). Averaged over all permutations, Quick Sort takes 2n ln(n) = 1.386 n log2(n) comparisons, which is O(n log n)."),
    ("B", "Merge Sort always divides the array into two equal halves regardless of element values. Its recurrence T(n) = 2T(n/2) + cn holds in Best, Worst, and Average cases, guaranteeing O(n log n) in all scenarios."),
    ("C", "Standard Merge Sort requires an auxiliary array of size n to merge two sorted halves without overwriting elements that have not yet been placed, yielding O(n) auxiliary space complexity."),
    ("C", "Merge Sort preserves the relative order of duplicate elements because ties are resolved in favor of the left subarray (stable). Standard Quick Sort swaps distant elements across the pivot, which disrupts relative order (unstable)."),
    ("C", "Median-of-Three chooses the median of A[low], A[mid], and A[high], preventing an extreme element from serving as pivot on sorted or reverse-sorted data. Randomized pivot selection chooses a random index uniformly, making the worst case statistically negligible."),
    ("B", "In the worst case, comparisons continue until only one element remains in one of the subarrays. Each comparison places exactly one element into the merged array, so at most (p + q - 1) comparisons are performed."),
    ("B", "By comparing elements in pairs and then comparing the winners to find the max and losers to find the min, the Divide-and-Conquer recurrence T(n) = 2T(n/2) + 2 with T(2) = 1 yields exactly (3n/2) - 2 comparisons."),
    ("B", "Standard matrix multiplication requires 8 recursive multiplications of size n/2, giving T(n) = 8T(n/2) + O(n^2) = O(n^3). Strassen used 7 multiplications, yielding T(n) = 7T(n/2) + O(n^2) = O(n^(log2 7)) = O(n^2.807)."),
    ("B", "In any binary search comparison tree for an array of n elements, there are n internal nodes (representing successful comparisons finding A[i]) and n + 1 external leaf nodes (representing unsuccessful search intervals).")
]

FITB_SOLUTIONS = [
    "Combines (or Merges) the solutions of the subproblems.",
    "11 comparisons (floor(log2(1024)) + 1 = 10 + 1 = 11 comparisons in the worst case).",
    "Pivot element.",
    "O(n) (linear auxiliary space for the temporary merge buffer).",
    "n + 1 (representing the n + 1 intervals where the absent key could fall)."
]

TF_SOLUTIONS = [
    ("False", "Standard Quick Sort degrades to O(n^2) when unbalanced partitioning occurs (e.g., sorted array with first element as pivot). Its worst-case time complexity is O(n^2), not O(n log n)."),
    ("True", "Merge Sort is stable because during the merge phase, when an element in the left subarray equals an element in the right subarray, the element from the left is copied first, preserving original order."),
    ("False", "Binary Search relies on O(1) random index access. A singly linked list requires sequential traversal taking O(n) steps to find the middle node, negating the logarithmic advantage."),
    ("True", "The divide-and-conquer approach groups elements into pairs, requiring 3 comparisons per pair instead of 4, yielding (3n/2) - 2 comparisons, an exact 25% reduction compared to naive 2n - 2."),
    ("False", "Quick Sort is in-place because it rearranges elements inside the original array without allocating a secondary buffer, using only O(log n) call stack space.")
]

SHORT_SOLUTIONS = [
    "The general control abstraction for Divide and Conquer divides an instance P of size n into k smaller subproblems P1, P2, ..., Pk (where k >= 1). If the instance is small (n <= n0), it is solved directly. Otherwise, the subproblems are solved recursively, and their solutions are combined using a combine procedure into the solution for P.",
    "Binary Search requires direct random access in O(1) time to compute mid = (low + high)/2 and inspect A[mid]. In a singly linked list, locating the middle node requires sequential traversal from the head taking O(n) time. Halving the search space still requires O(n) work per level, making overall search time O(n) rather than O(log n).",
    "The pivot in Quick Sort is a selected element used as a reference benchmark. The partition algorithm rearranges the array such that all elements smaller than or equal to the pivot are placed to its left, and all elements greater than or equal are placed to its right. The pivot ends up at its final sorted position.",
    "Best-case recurrence: T(n) = 2T(n/2) + cn => T(n) = O(n log n), occurring when partition splits the array into two equal halves. Worst-case recurrence: T(n) = T(n - 1) + cn => T(n) = O(n^2), occurring when partition produces subproblems of size 0 and n - 1.",
    "The Median-of-Three heuristic evaluates the first element A[low], middle element A[mid], and last element A[high], and picks their median as the pivot. On already sorted or reverse-sorted arrays, this guarantees that the pivot is the true median, splitting the array into equal halves and completely avoiding the O(n^2) degenerate case.",
    "In a Binary Search comparison tree, internal nodes represent elements present in the array (successful search outcomes, totaling n nodes). External nodes (represented as square leaf boxes, totaling n + 1 nodes) represent ranges between elements or outside the boundaries where a missing target would fall (unsuccessful search outcomes).",
    "Merge Sort is preferred for linked lists because merging two linked lists requires only pointer updates with O(1) auxiliary space and sequential access without random addressing. For external files on magnetic or solid-state disks, Merge Sort accesses data sequentially in large streaming blocks, minimizing disk seek times.",
    "The maximum number of comparisons to merge two sorted arrays of lengths p and q is p + q - 1. This occurs when elements strictly alternate between the two arrays (e.g., A = [1, 3, 5] and B = [2, 4, 6]; 5 comparisons are required to place all 6 elements).",
    "Standard Quick Sort is unstable because the partition procedure performs long-range swaps across the pivot, which can reorder identical elements. For example, sorting [(3, a), (3, b), (2, c)] with pivot 2 will swap (3, a) with (2, c), placing (3, a) after (3, b) and violating original order.",
    "The recurrence relation for finding both Min and Max is T(n) = 2T(n/2) + 2 for n > 2, with base cases T(1) = 0 and T(2) = 1. Solving for n being a power of 2 yields exactly T(n) = (3n/2) - 2 element comparisons."
]

LONG_SOLUTIONS = [
    """Divide and Conquer Algorithmic Paradigm:

1. General Control Abstraction:
Algorithm DAndC(P) {
    if Small(P) then
        return Solve(P);
    else {
        Divide P into subproblems P1, P2, ..., Pk;
        Apply DAndC to each subproblem;
        return Combine(DAndC(P1), DAndC(P2), ..., DAndC(Pk));
    }
}
Where Small(P) is a boolean function that returns true when problem size n <= n0 (a constant threshold where direct solution is faster than recursive overhead).

2. General Recurrence Relation:
T(n) = { g(n),                         for n <= n0
       { a*T(n/b) + f(n),             for n > n0
where:
- 'a' is the number of subproblems generated per recursive call (a >= 1).
- 'n/b' is the reduced size of each subproblem (b > 1).
- 'f(n)' is the computational cost of dividing problem P and combining the solutions.

3. Notable Applications:
(a) Binary Search: a = 1, b = 2, f(n) = O(1) => T(n) = O(log n).
(b) Merge Sort: a = 2, b = 2, f(n) = O(n) => T(n) = O(n log n).
(c) Quick Sort: Average case a = 2, b = 2, f(n) = O(n) => T(n) = O(n log n).
(d) Strassen's Matrix Multiplication: a = 7, b = 2, f(n) = O(n^2) => T(n) = O(n^2.807).""",

    """Comprehensive Treatment of Binary Search:

1. Iterative Binary Search Pseudocode:
Algorithm BinarySearchIterative(A, n, x) {
    low = 1; high = n;
    while (low <= high) do {
        mid = low + (high - low) / 2;
        if (A[mid] == x) return mid;
        else if (A[mid] > x) high = mid - 1;
        else low = mid + 1;
    }
    return -1; // Unsuccessful search
}

2. Comparison Tree for n = 7 (Array A = [10, 20, 30, 40, 50, 60, 70]):
                      [40] (mid=4)
                    /              \\
             [20] (mid=2)          [60] (mid=6)
            /           \\         /           \\
        [10] (1)     [30] (3)   [50] (5)     [70] (7)
        /   \\        /   \\      /   \\        /   \\
       E0    E1     E2    E3    E4    E5     E6    E7
- Internal nodes (circles) = 7 (successful keys).
- External nodes (squares E0..E7) = 8 (unsuccessful ranges).

3. Average Successful Search Length (ASL):
Number of nodes at Level 1 = 1 (1 comparison).
Number of nodes at Level 2 = 2 (2 comparisons each = 4).
Number of nodes at Level 3 = 4 (3 comparisons each = 12).
Internal Path Length I = 1*1 + 2*2 + 4*3 = 1 + 4 + 12 = 17.
ASL = (1/n) * I = 17 / 7 approx 2.43 comparisons.
For general n: ASL = O(log n). Worst-case = floor(log2(n)) + 1.""",

    """Analysis of Quick Sort and Partitioning Schemes:

1. Hoare's Partition Algorithm:
Algorithm HoarePartition(A, low, high) {
    pivot = A[low];
    i = low - 1;
    j = high + 1;
    while (true) do {
        repeat i = i + 1 until (A[i] >= pivot);
        repeat j = j - 1 until (A[j] <= pivot);
        if (i >= j) return j;
        swap(A[i], A[j]);
    }
}

2. Lomuto's Partition Algorithm:
Algorithm LomutoPartition(A, low, high) {
    pivot = A[high];
    i = low - 1;
    for j = low to high - 1 do {
        if (A[j] <= pivot) then {
            i = i + 1;
            swap(A[i], A[j]);
        }
    }
    swap(A[i + 1], A[high]);
    return i + 1;
}

3. Worst-Case Derivation:
If the input is already sorted and pivot is A[low], Hoare partition returns j = low.
Subproblem sizes are 0 and n - 1.
Recurrence: T(n) = T(0) + T(n - 1) + cn = T(n - 1) + cn.
T(n) = c*n + c*(n - 1) + ... + c*1 = c * [n(n + 1)/2] = O(n^2).

4. Average-Case Derivation:
Assuming every split rank k (from 0 to n - 1) is equally likely with probability 1/n:
T(n) = cn + (1/n) * sum_{k=0}^{n-1} [T(k) + T(n - 1 - k)] = cn + (2/n) * sum_{k=0}^{n-1} T(k).
Multiplying by n: n*T(n) = cn^2 + 2 * sum_{k=0}^{n-1} T(k).
Subtracting (n - 1)*T(n - 1):
n*T(n) - (n - 1)*T(n - 1) = 2cn + 2*T(n - 1).
=> n*T(n) = (n + 1)*T(n - 1) + 2cn.
Dividing by n(n + 1): T(n)/(n + 1) = T(n - 1)/n + 2c/(n + 1).
Summing telescoping terms: T(n) approx 2c(n + 1) * ln(n) = 1.386 c n log2(n) = O(n log n).""",

    """Detailed Analysis of Merge Sort:

1. Algorithm Specification:
Algorithm MergeSort(A, low, high) {
    if (low < high) then {
        mid = low + (high - low) / 2;
        MergeSort(A, low, mid);
        MergeSort(A, mid + 1, high);
        Merge(A, low, mid, high);
    }
}

Algorithm Merge(A, low, mid, high) {
    i = low; j = mid + 1; k = low;
    create auxiliary array B[low..high];
    while (i <= mid and j <= high) do {
        if (A[i] <= A[j]) then {   // '<=' guarantees stability!
            B[k] = A[i]; i = i + 1;
        } else {
            B[k] = A[j]; j = j + 1;
        }
        k = k + 1;
    }
    while (i <= mid) do { B[k] = A[i]; i = i + 1; k = k + 1; }
    while (j <= high) do { B[k] = A[j]; j = j + 1; k = k + 1; }
    for p = low to high do A[p] = B[p];
}

2. Recurrence and Proof:
T(n) = 2T(n/2) + cn for n > 1, with T(1) = 0.
By Master Theorem: a = 2, b = 2, f(n) = cn => n^(log_2 2) = n.
Since f(n) = Θ(n), Case 2 applies: T(n) = Θ(n log n) in Best, Worst, and Average cases.

3. Stability and Space Complexity:
- Stability: The condition 'A[i] <= A[j]' ensures that whenever duplicate keys appear in left and right halves, the duplicate from the left subarray is placed into B before the one from the right subarray.
- Space Complexity: Merging two subarrays of combined size n requires an auxiliary buffer B of size n. Hence, auxiliary space is O(n).""",

    """Comprehensive Comparison: Quick Sort vs Merge Sort:

1. Time Complexity:
- Quick Sort: Best = O(n log n), Average = O(n log n), Worst = O(n^2).
- Merge Sort: Best = O(n log n), Average = O(n log n), Worst = O(n log n).

2. Auxiliary Space:
- Quick Sort: O(log n) call stack space (in-place).
- Merge Sort: O(n) auxiliary buffer space (out-of-place for arrays).

3. Stability:
- Quick Sort: Unstable (swaps across long distances).
- Merge Sort: Stable (strictly preserves initial order for equal keys).

4. Cache Locality:
- Quick Sort exhibits excellent spatial locality because inner loops scan sequentially from ends toward center in cache.
- Merge Sort has poorer cache locality due to frequent data copying between main array and temporary buffer.

5. Suitability for Data Structures:
- Quick Sort is ideal for contiguous arrays with random access.
- Merge Sort is optimal for linked lists (merging requires O(1) pointer updates without extra space) and external storage files.

6. Constant Factors:
- In practice, Quick Sort runs 2x to 3x faster than Merge Sort on in-memory arrays because of lower constant factors in inner partitioning loops.""",

    """Divide-and-Conquer Maximum and Minimum Algorithm:

1. Algorithm Specification:
Algorithm MaxMin(A, low, high, max, min) {
    if (low == high) then {                   // Base Case 1: 1 element
        max = A[low]; min = A[low];
    } else if (low == high - 1) then {        // Base Case 2: 2 elements
        if (A[low] > A[high]) then {
            max = A[low]; min = A[high];
        } else {
            max = A[high]; min = A[low];
        }
    } else {                                  // Recursive Case: > 2 elements
        mid = (low + high) / 2;
        MaxMin(A, low, mid, max1, min1);
        MaxMin(A, mid + 1, high, max2, min2);
        max = (max1 > max2) ? max1 : max2;    // 1 comparison
        min = (min1 < min2) ? min1 : min2;    // 1 comparison
    }
}

2. Recurrence Relation:
For n = high - low + 1 (assuming n is a power of 2):
T(n) = { 0,                     for n = 1
       { 1,                     for n = 2
       { 2T(n/2) + 2,           for n > 2

3. Derivation of Comparison Count:
T(n) = 2T(n/2) + 2
     = 2[2T(n/4) + 2] + 2 = 4T(n/4) + 4 + 2
     = 2^k * T(n / 2^k) + sum_{i=1}^k 2^i.
When n / 2^k = 2 => 2^k = n/2 => k = log2(n) - 1.
T(n) = (n/2) * T(2) + [2^(k+1) - 2]
     = (n/2) * 1 + [2^(log2(n)) - 2]
     = n/2 + n - 2 = (3n / 2) - 2.
Comparison:
- Naive algorithm: Scans array sequentially, comparing each element with current min and max => 2n - 2 comparisons.
- Divide and Conquer saves exactly (2n - 2) - (1.5n - 2) = 0.5n comparisons (a 25% computational savings).""",

    """Strassen's Matrix Multiplication Algorithm:

1. Standard Matrix Multiplication:
Multiplying two n x n matrices requires:
C_ij = sum_{k=1}^n A_ik * B_kj
This involves 8 sub-multiplications of size (n/2) x (n/2) and 4 additions of size (n/2) x (n/2).
Recurrence: T(n) = 8T(n/2) + O(n^2) => T(n) = O(n^3).

2. Strassen's Breakthrough:
Volker Strassen (1969) showed that matrix multiplication can be performed using only 7 multiplications:
P1 = A11 * (B12 - B22)
P2 = (A11 + A12) * B22
P3 = (A21 + A22) * B11
P4 = A22 * (B21 - B11)
P5 = (A11 + A22) * (B11 + B22)
P6 = (A12 - A22) * (B21 + B22)
P7 = (A11 - A21) * (B11 + B12)

3. Combining Submatrices:
C11 = P5 + P4 - P2 + P6
C12 = P1 + P2
C21 = P3 + P4
C22 = P5 + P1 - P3 - P7

4. Recurrence and Complexity:
T(n) = 7T(n/2) + 18*(n/2)^2 = 7T(n/2) + (9/2)*n^2.
Applying Master Theorem:
a = 7, b = 2, f(n) = O(n^2).
n^(log_b a) = n^(log_2 7) approx n^2.8074.
Since f(n) = O(n^(2.807 - eps)) with eps approx 0.807 > 0, Case 1 applies:
T(n) = Θ(n^(log_2 7)) = Θ(n^2.807).
For large n (typically n > 128), Strassen's algorithm runs significantly faster than standard O(n^3) matrix multiplication.""",

    """Randomized Quick Sort:

1. The Vulnerability of Deterministic Quick Sort:
If an adversary knows that Quick Sort always picks A[low] as pivot, they can provide a pre-sorted array, forcing worst-case O(n^2) time.

2. Randomized Quick Sort Algorithm:
Algorithm RandomizedPartition(A, low, high) {
    pivot_idx = Random(low, high);      // Choose random index uniformly
    swap(A[pivot_idx], A[low]);         // Swap chosen pivot to low
    return HoarePartition(A, low, high);
}

Algorithm RandomizedQuickSort(A, low, high) {
    if (low < high) then {
        p = RandomizedPartition(A, low, high);
        RandomizedQuickSort(A, low, p);
        RandomizedQuickSort(A, p + 1, high);
    }
}

3. Mathematical Proof of Expected Time O(n log n):
Let z1, z2, ..., zn be the elements of array A sorted in increasing order.
Let X_ij be an indicator random variable that equals 1 if zi is compared with zj during the execution, and 0 otherwise.
Total comparisons X = sum_{i=1}^{n-1} sum_{j=i+1}^n X_ij.
By Linearity of Expectation: E[X] = sum_{i=1}^{n-1} sum_{j=i+1}^n Pr(zi is compared with zj).
zi and zj are compared if and only if either zi or zj is chosen as the pivot first among the set {zi, zi+1, ..., zj}.
The number of elements in this set is j - i + 1. Since pivots are chosen uniformly at random:
Pr(zi is compared with zj) = 2 / (j - i + 1).
Thus:
E[X] = sum_{i=1}^{n-1} sum_{j=i+1}^n 2 / (j - i + 1)
     <= sum_{i=1}^n sum_{k=1}^{n-i} 2 / (k + 1)
     <= 2 * sum_{i=1}^n sum_{k=1}^n (1 / k)
     = 2 * n * ln(n) = O(n log n).
The expected running time is strictly O(n log n) regardless of the input order!""",

    """External Sorting with Multi-Way Merge Sort:

1. Challenge:
When sorting files of several gigabytes or terabytes, the data cannot fit into the physical RAM (main memory). External sorting algorithms minimize I/O disk seeks.

2. Phase 1: Run Generation:
- Read a block of records of size M (available RAM capacity) into memory.
- Sort the records in memory using an efficient internal sort (e.g., Quick Sort or Replacement Selection).
- Write the sorted block (called a 'run') back to disk.
- Repeat until the entire file is converted into k = ceil(N / M) sorted runs on disk.

3. Phase 2: Multi-Way Merge Phase:
- Allocate k input buffers in RAM (one for each run) and one output buffer.
- Use a Min-Heap (or Tournament Tree / Selection Tree) of size k to repeatedly select the minimum element among the heads of all k active runs.
- Output the minimum element to the output buffer.
- When the output buffer fills, flush it to the output disk file.
- When an input buffer empties, read the next block from that run.
- Repeat until all runs are completely merged into a single sorted file.
Number of passes over data = ceil(log_k(N/M)). Total I/O cost = O(N * log_k(N/M)).""",

    """Analysis of Unbalanced Partition Skew in Quick Sort:

Theorem: Even if the partition procedure produces a highly unbalanced 99-to-1 split at every recursive level, the time complexity of Quick Sort remains O(n log n).

Proof:
Assume that at every step, the partition splits a problem of size n into subproblems of size 0.01n and 0.99n, with combine/partition cost cn:
T(n) = T(0.01n) + T(0.99n) + cn.

1. Construct the Recursion Tree:
- Level 0: 1 node of size n. Work = cn.
- Level 1: Nodes of size 0.01n and 0.99n. Work = c*(0.01n) + c*(0.99n) = cn.
- Level 2: Work = c*(0.0001n) + 2*c*(0.0099n) + c*(0.9801n) = cn.
- At every complete level, the total work sums to exactly cn.

2. Tree Depth Analysis:
- The shortest branch terminates when (0.01)^k * n = 1 => k_min = log_{100}(n) = (ln n) / (ln 100).
- The longest branch terminates when (0.99)^k * n = 1 => k_max = log_{1/0.99}(n) = (ln n) / (-ln 0.99) approx 99.5 * ln(n).
- Since k_max = O(log n), the maximum depth of the tree is bounded by a constant multiple of log n.

3. Total Work:
Total Work <= cn * k_max = cn * [99.5 * ln(n)] = O(n log n).
Conclusion: As long as the split ratio is proportional (any constant alpha such that 0 < alpha < 0.5), the depth of the recursion tree is O(log n) and the overall running time is O(n log n). The quadratic worst case O(n^2) only occurs when the subproblem size decreases by a constant (e.g., n - 1 and 0)."""
]

ALGO_SOLUTIONS = [
    """Algorithm QuickSort(A, low, high)
// Input: Array A[low..high] to be sorted in non-decreasing order
// Output: Sorted array A[low..high]
1. if (low < high) then {
2.     p = HoarePartition(A, low, high);   // p is the split index
3.     QuickSort(A, low, p);               // Sort left subarray
4.     QuickSort(A, p + 1, high);           // Sort right subarray
5. }

Algorithm HoarePartition(A, low, high)
// Rearranges A[low..high] around pivot A[low]
1. pivot = A[low];
2. i = low - 1;
3. j = high + 1;
4. while (true) do {
5.     repeat i = i + 1 until (A[i] >= pivot);
6.     repeat j = j - 1 until (A[j] <= pivot);
7.     if (i >= j) then
8.         return j;
9.     swap(A[i], A[j]);
10. }

Loop Invariant: At the start of each iteration of the while loop, all elements A[low..i-1] <= pivot and all elements A[j+1..high] >= pivot.""",

    """Algorithm MergeSort(A, low, high)
// Input: Array A[low..high]
// Output: Sorted array A[low..high]
1. if (low < high) then {
2.     mid = low + (high - low) / 2;
3.     MergeSort(A, low, mid);
4.     MergeSort(A, mid + 1, high);
5.     Merge(A, low, mid, high);
6. }

Algorithm Merge(A, low, mid, high)
// Merges sorted subarrays A[low..mid] and A[mid+1..high] into A[low..high]
1. i = low; j = mid + 1; k = low;
2. allocate temporary array B[low..high];
3. while (i <= mid and j <= high) do {
4.     if (A[i] <= A[j]) then {
5.         B[k] = A[i]; i = i + 1;
6.     } else {
7.         B[k] = A[j]; j = j + 1;
8.     }
9.     k = k + 1;
10. }
11. while (i <= mid) do { B[k] = A[i]; i = i + 1; k = k + 1; }
12. while (j <= high) do { B[k] = A[j]; j = j + 1; k = k + 1; }
13. for p = low to high do { A[p] = B[p]; }""",

    """Algorithm MaxMin(A, low, high, var max, var min)
// Input: Array A[low..high]
// Output: Maximum and Minimum values in variables max and min
1. if (low == high) then {             // Single element case
2.     max = A[low]; min = A[low];
3.     return;
4. }
5. if (low == high - 1) then {         // Two element base case
6.     if (A[low] > A[high]) then {
7.         max = A[low]; min = A[high];
8.     } else {
9.         max = A[high]; min = A[low];
10.    }
11.    return;
12. }
13. mid = low + (high - low) / 2;
14. MaxMin(A, low, mid, max1, min1);
15. MaxMin(A, mid + 1, high, max2, min2);
16. if (max1 > max2) then max = max1; else max = max2;
17. if (min1 < min2) then min = min1; else min = min2;""",

    """Algorithm BinarySearchIterative(A, n, x)
// Input: Sorted array A[1..n], size n, search target x
// Output: Index of x if found; otherwise -1
1. low = 1;
2. high = n;
3. while (low <= high) do {
4.     mid = low + (high - low) / 2;     // Prevents integer overflow
5.     if (A[mid] == x) then {
6.         return mid;                   // Target found
7.     } else if (A[mid] > x) then {
8.         high = mid - 1;               // Discard right half
9.     } else {
10.        low = mid + 1;                // Discard left half
11.    }
12. }
13. return -1;                           // Target absent""",

    """Algorithm RandomizedPartition(A, low, high)
// Uniformly chooses a random pivot index and delegates to standard partition
1. r = UniformRandom(low, high);         // Pick integer in [low, high]
2. swap(A[r], A[low]);                   // Move random pivot to first position
3. return HoarePartition(A, low, high);

Algorithm RandomizedQuickSort(A, low, high)
1. if (low < high) then {
2.     p = RandomizedPartition(A, low, high);
3.     RandomizedQuickSort(A, low, p);
4.     RandomizedQuickSort(A, p + 1, high);
5. }"""
]

NUM_SOLUTIONS = [
    """Problem 1 Solution: Trace Quick Sort on A = [44, 75, 23, 43, 55, 12, 64, 77, 33]
Initial Array: [44, 75, 23, 43, 55, 12, 64, 77, 33] (Indices 0 to 8)

Step 1: Partition(A, 0, 8) with Pivot = 44:
- i starts at -1, advances to index 1 (A[1] = 75 >= 44).
- j starts at 9, moves down to index 8 (A[8] = 33 <= 44).
- Swap A[1] and A[8]: Array becomes [44, 33, 23, 43, 55, 12, 64, 77, 75].
- i advances to index 4 (A[4] = 55 >= 44).
- j moves down to index 5 (A[5] = 12 <= 44).
- Swap A[4] and A[5]: Array becomes [44, 33, 23, 43, 12, 55, 64, 77, 75].
- i advances to index 5 (A[5] = 55 >= 44).
- j moves down to index 4 (A[4] = 12 <= 44).
- Since i (5) >= j (4), partition terminates and returns split index j = 4.
Left Subarray (0..4): [44, 33, 23, 43, 12] (all <= 44)
Right Subarray (5..8): [55, 64, 77, 75] (all >= 44)

Step 2: Recursively sort Left Subarray A[0..4] = [44, 33, 23, 43, 12] with Pivot = 44:
- i stops at 0 (A[0] = 44). j moves to 4 (A[4] = 12 <= 44).
- Swap A[0] and A[4]: [12, 33, 23, 43, 44].
- Next pointers cross at j = 3.
- Subproblems: [12, 33, 23, 43] and [44].
Continuing recursively on [12, 33, 23, 43] yields [12, 23, 33, 43].
Left sorted result: [12, 23, 33, 43, 44].

Step 3: Recursively sort Right Subarray A[5..8] = [55, 64, 77, 75] with Pivot = 55:
- Pivot 55 is already smallest; split gives [55] and [64, 77, 75].
- Sorting [64, 77, 75] yields [64, 75, 77].
Right sorted result: [55, 64, 75, 77].

Final Combined Sorted Array:
[12, 23, 33, 43, 44, 55, 64, 75, 77].""",

    """Problem 2 Solution: Trace Merge Sort on A = [38, 27, 43, 3, 9, 82, 10]
Length n = 7. Indices 0 to 6.

1. Divide Phase (Recursion Tree):
- [38, 27, 43, 3, 9, 82, 10] split at mid = 3:
  -> Left: [38, 27, 43, 3] (0..3)
  -> Right: [9, 82, 10] (4..6)
- Subdivide Left [38, 27, 43, 3] at mid = 1:
  -> [38, 27] and [43, 3]
  -> [38, 27] splits into [38] and [27]
  -> [43, 3] splits into [43] and [3]
- Subdivide Right [9, 82, 10] at mid = 5:
  -> [9, 82] and [10]
  -> [9, 82] splits into [9] and [82]

2. Conquer & Merge Phase:
- Merge([38], [27]) -> [27, 38]
- Merge([43], [3]) -> [3, 43]
- Merge([27, 38], [3, 43]):
  Compare 27 and 3 -> take 3
  Compare 27 and 43 -> take 27
  Compare 38 and 43 -> take 38
  Take remaining 43 -> [3, 27, 38, 43]
- Merge([9], [82]) -> [9, 82]
- Merge([9, 82], [10]):
  Compare 9 and 10 -> take 9
  Compare 82 and 10 -> take 10
  Take remaining 82 -> [9, 10, 82]
- Final Merge([3, 27, 38, 43], [9, 10, 82]):
  Compare 3 and 9 -> [3]
  Compare 27 and 9 -> [3, 9]
  Compare 27 and 10 -> [3, 9, 10]
  Compare 27 and 82 -> [3, 9, 10, 27]
  Compare 38 and 82 -> [3, 9, 10, 27, 38]
  Compare 43 and 82 -> [3, 9, 10, 27, 38, 43]
  Copy remaining 82 -> [3, 9, 10, 27, 38, 43, 82]

Final Sorted Array: [3, 9, 10, 27, 38, 43, 82].""",

    """Problem 3 Solution: Binary Search Tracing
Sorted Array A = [11, 22, 33, 44, 55, 66, 77, 88, 99], n = 9.

(a) Search for x = 77 (Successful Search):
- Iteration 1: low = 1, high = 9.
  mid = 1 + (9 - 1)/2 = 5. A[5] = 55.
  Since A[5] (55) < 77, search right: low = mid + 1 = 6.
- Iteration 2: low = 6, high = 9.
  mid = 6 + (9 - 6)/2 = 7. A[7] = 77.
  Since A[7] (77) == 77, Target Found at index 7!
Total Comparisons: 2 midpoint comparisons. Result: Index 7.

(b) Search for x = 25 (Unsuccessful Search):
- Iteration 1: low = 1, high = 9.
  mid = 5, A[5] = 55. Since 55 > 25, search left: high = mid - 1 = 4.
- Iteration 2: low = 1, high = 4.
  mid = 1 + (4 - 1)/2 = 2. A[2] = 22.
  Since 22 < 25, search right: low = mid + 1 = 3.
- Iteration 3: low = 3, high = 4.
  mid = 3 + (4 - 3)/2 = 3. A[3] = 33.
  Since 33 > 25, search left: high = mid - 1 = 2.
- Iteration 4: low = 3, high = 2.
  Condition (low <= high) evaluates to (3 <= 2) which is False.
Loop terminates. Target 25 is absent. Return -1.
Total Comparisons: 3 comparisons.""",

    """Problem 4 Solution: Divide-and-Conquer Min-Max on A = [22, 13, -5, -8, 15, 60, 17, 31], n = 8
Splitting Tree:
- Level 0: [22, 13, -5, -8, 15, 60, 17, 31] (1..8)
  Split into Left [22, 13, -5, -8] (1..4) and Right [15, 60, 17, 31] (5..8)

- Level 1 Left: [22, 13, -5, -8]
  Split into [22, 13] (1..2) and [-5, -8] (3..4)
  Base Case [22, 13]: Compare 22 > 13 (1 comp) => max = 22, min = 13.
  Base Case [-5, -8]: Compare -5 > -8 (1 comp) => max = -5, min = -8.
  Combine [22, 13] and [-5, -8]:
  Compare max: 22 > -5 (1 comp) => max = 22.
  Compare min: 13 < -8 (1 comp) => min = -8.
  Left Result: max = 22, min = -8. Comparisons = 1 + 1 + 2 = 4.

- Level 1 Right: [15, 60, 17, 31]
  Split into [15, 60] (5..6) and [17, 31] (7..8)
  Base Case [15, 60]: Compare 15 > 60 (1 comp) => max = 60, min = 15.
  Base Case [17, 31]: Compare 17 > 31 (1 comp) => max = 31, min = 17.
  Combine [15, 60] and [17, 31]:
  Compare max: 60 > 31 (1 comp) => max = 60.
  Compare min: 15 < 17 (1 comp) => min = 15.
  Right Result: max = 60, min = 15. Comparisons = 1 + 1 + 2 = 4.

- Level 0 Combine Left and Right:
  Compare max: 22 > 60 (1 comp) => global max = 60.
  Compare min: -8 < 15 (1 comp) => global min = -8.
  Combine comparisons = 2.

Total Comparisons Made = 4 + 4 + 2 = 10 comparisons.
Formula check: (3n / 2) - 2 = (3 * 8 / 2) - 2 = 12 - 2 = 10 comparisons. Matches exactly!
Final Output: Maximum = 60, Minimum = -8.""",

    """Problem 5 Solution: Worst-Case Quick Sort Trace on A = [10, 20, 30, 40, 50], n = 5
Initial: [10, 20, 30, 40, 50] with Pivot = A[0] = 10.

- Call 1: Size 5, A = [10, 20, 30, 40, 50]. Pivot = 10.
  Comparisons made during partition:
  A[1] vs 10, A[2] vs 10, A[3] vs 10, A[4] vs 10 => 4 comparisons.
  Partition yields subproblems of size 0 and 4: [] and [20, 30, 40, 50].

- Call 2: Size 4, A = [20, 30, 40, 50]. Pivot = 20.
  Comparisons made:
  A[2] vs 20, A[3] vs 20, A[4] vs 20 => 3 comparisons.
  Partition yields subproblems of size 0 and 3: [] and [30, 40, 50].

- Call 3: Size 3, A = [30, 40, 50]. Pivot = 30.
  Comparisons made:
  A[3] vs 30, A[4] vs 30 => 2 comparisons.
  Partition yields subproblems of size 0 and 2: [] and [40, 50].

- Call 4: Size 2, A = [40, 50]. Pivot = 40.
  Comparisons made:
  A[4] vs 40 => 1 comparison.
  Partition yields subproblems of size 0 and 1: [] and [50].

- Call 5: Size 1, A = [50]. Base case reached (0 comparisons).

Total Comparisons:
4 + 3 + 2 + 1 = 10 comparisons.
General formula for worst case: sum_{i=1}^{n-1} i = n(n - 1) / 2.
For n = 5: 5 * 4 / 2 = 10 comparisons.
Notice recursion tree depth is n = 5 (completely degenerate linear tree), proving T(n) = Θ(n^2)."""
]
