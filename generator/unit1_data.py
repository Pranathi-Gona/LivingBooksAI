"""
unit1_data.py - Unit I: Introduction
Test item data and complete model solutions for Unit I.
"""

TOPICS = [
    "Algorithm Concept & Criteria",
    "Pseudocode Representation",
    "Performance Analysis (Apriori vs Aposteriori)",
    "Space Complexity (Fixed vs Variable Space)",
    "Time Complexity of Iterative Algorithms",
    "Time Complexity of Recursive Algorithms",
    "Asymptotic Notations",
    "Big O Notation",
    "Omega Notation",
    "Theta Notation",
    "Little o Notation"
]

MCQS = [
    {
        "q": "Which of the following is NOT one of the five mandatory criteria of an algorithm as formulated by Ellis Horowitz, Sartaj Sahni, and Donald Knuth?",
        "opts": [
            "Definiteness: Each instruction must be clear and unambiguous.",
            "Finiteness: The algorithm must terminate after a finite number of steps for all inputs.",
            "Compilation: The algorithm must be directly written in executable machine code.",
            "Effectiveness: Every operation must be sufficiently basic to be executed in principle."
        ]
    },
    {
        "q": "Apriori analysis of an algorithm differs fundamentally from Aposteriori testing because Apriori analysis:",
        "opts": [
            "Measures the actual execution time on a specific CPU using benchmarking profilers.",
            "Provides a theoretical, machine-independent estimate of execution time as a function of input size.",
            "Requires the complete program to be coded, compiled, and executed on target hardware.",
            "Is dependent on the compiler optimization flags, operating system, and hardware architecture."
        ]
    },
    {
        "q": "In the space complexity model S(P) = c + Sp(I), the term Sp(I) represents:",
        "opts": [
            "The fixed instruction space occupied by the compiled binary instructions.",
            "The space occupied by simple scalar constants and global variables.",
            "The variable space requirements that depend on the instance characteristics of input I.",
            "The constant system overhead reserved by the operating system kernel."
        ]
    },
    {
        "q": "For a recursive function with a recursion tree of depth d, where each stack frame allocates a constant amount of memory c, the maximum call stack space complexity is:",
        "opts": [
            "O(1)",
            "O(d)",
            "O(2^d)",
            "O(d!)"
        ]
    },
    {
        "q": "Consider the following loop segment:\nfor (int i = 1; i <= n; i++) {\n    for (int j = 1; j <= i; j++) {\n        count++;\n    }\n}\nWhat is the exact number of times 'count++' is executed?",
        "opts": [
            "n^2",
            "n(n - 1) / 2",
            "n(n + 1) / 2",
            "n(n + 1)(2n + 1) / 6"
        ]
    },
    {
        "q": "By formal mathematical definition, f(n) = O(g(n)) if and only if there exist positive constants c and n0 such that:",
        "opts": [
            "f(n) >= c * g(n) for all n >= n0",
            "f(n) <= c * g(n) for all n >= n0",
            "c1 * g(n) <= f(n) <= c2 * g(n) for all n >= n0",
            "lim_{n -> inf} [f(n) / g(n)] = 0"
        ]
    },
    {
        "q": "The Big-Omega (Ω) notation provides what type of bound on the execution time of an algorithm?",
        "opts": [
            "Asymptotically tight bound",
            "Asymptotic upper bound",
            "Asymptotic lower bound",
            "Strict non-tight upper bound"
        ]
    },
    {
        "q": "If f(n) = Θ(g(n)), which of the following assertions MUST be mathematically true?",
        "opts": [
            "f(n) = O(g(n)) and f(n) = Ω(g(n)) simultaneously",
            "f(n) = o(g(n))",
            "lim_{n -> inf} [f(n) / g(n)] = inf",
            "f(n) and g(n) must be strictly identical polynomial functions"
        ]
    },
    {
        "q": "The Little-o notation f(n) = o(g(n)) is formally defined in terms of limits as:",
        "opts": [
            "lim_{n -> inf} [f(n) / g(n)] = 1",
            "lim_{n -> inf} [f(n) / g(n)] = c, where 0 < c < inf",
            "lim_{n -> inf} [f(n) / g(n)] = 0",
            "lim_{n -> inf} [f(n) / g(n)] = inf"
        ]
    },
    {
        "q": "Which of the following correctly orders the asymptotic growth rates of functions from slowest growing to fastest growing?",
        "opts": [
            "1 < log n < sqrt(n) < n < n log n < n^2 < 2^n < n!",
            "1 < sqrt(n) < log n < n < n^2 < n log n < 2^n < n!",
            "1 < log n < n < sqrt(n) < n log n < 2^n < n^2 < n!",
            "1 < log n < sqrt(n) < n log n < n < n^2 < n! < 2^n"
        ]
    },
    {
        "q": "What is the time complexity of the following code snippet?\nint i = 1;\nwhile (i < n) {\n    i = i * 2;\n}",
        "opts": [
            "O(n)",
            "O(log_2 n)",
            "O(n log n)",
            "O(sqrt(n))"
        ]
    },
    {
        "q": "What is the time complexity of the following code snippet?\nint i = 2;\nwhile (i < n) {\n    i = i * i;\n}",
        "opts": [
            "O(log_2 n)",
            "O(sqrt(n))",
            "O(log_2(log_2 n))",
            "O(n / 2)"
        ]
    },
    {
        "q": "Using the Master Theorem, what is the asymptotic solution for the recurrence relation T(n) = 2T(n/2) + n?",
        "opts": [
            "Θ(n)",
            "Θ(n log n)",
            "Θ(n^2)",
            "Θ(log n)"
        ]
    },
    {
        "q": "For the recurrence relation T(n) = T(n - 1) + 1 with base case T(1) = 1, what is the closed-form solution?",
        "opts": [
            "O(log n)",
            "O(n)",
            "O(n^2)",
            "O(2^n)"
        ]
    },
    {
        "q": "If f(n) = O(g(n)) and g(n) = O(h(n)), then f(n) = O(h(n)). This fundamental property of asymptotic notation is known as:",
        "opts": [
            "Reflexivity",
            "Symmetry",
            "Transitivity",
            "Transpose Symmetry"
        ]
    }
]

FITB = [
    "The algorithm property requiring every instruction to be clear, unambiguous, and precisely defined is known as ____________.",
    "In algorithm performance evaluation, the variable memory required to store return addresses and local variables during recursive calls is allocated on the ____________.",
    "The formal mathematical relation f(n) = o(g(n)) holds if and only if the limit of f(n)/g(n) as n approaches infinity is equal to ____________.",
    "For an iterative loop of the form 'for (int i = 1; i <= n; i *= 3)', the body of the loop executes precisely ____________ times.",
    "According to the Master Theorem for T(n) = a*T(n/b) + f(n), if f(n) = Θ(n^(log_b(a))), then the overall time complexity is T(n) = ____________."
]

TF = [
    {
        "q": "An algorithm is permitted to execute an infinite number of instructions as long as it generates the correct output for every possible input.",
        "val": "False",
        "exp": "By the Finiteness criterion of Ellis Horowitz and Donald Knuth, an algorithm must terminate after a finite number of steps for all valid problem instances."
    },
    {
        "q": "If an algorithm has a time complexity f(n) = O(g(n)), it is mathematically guaranteed that g(n) = Ω(f(n)).",
        "val": "True",
        "exp": "This follows directly from the transpose symmetry property of asymptotic notations: f(n) = O(g(n)) <=> g(n) = Ω(f(n))."
    },
    {
        "q": "Aposteriori testing provides a machine-independent characterization of algorithm performance by evaluating asymptotic step counts.",
        "val": "False",
        "exp": "Aposteriori testing involves benchmarking compiled code on actual hardware, which is machine-dependent. Apriori analysis provides the machine-independent asymptotic evaluation."
    },
    {
        "q": "The Little-o notation f(n) = o(g(n)) allows f(n) and g(n) to have the exact same rate of growth (i.e., f(n) = Θ(g(n))).",
        "val": "False",
        "exp": "Little-o represents a strictly loose upper bound where lim_{n->inf} [f(n)/g(n)] = 0. If f(n) = Θ(g(n)), the limit is a non-zero constant, so f(n) cannot be o(g(n))."
    },
    {
        "q": "An iterative algorithm that reverses an array in-place using two index pointers requires O(1) auxiliary space.",
        "val": "True",
        "exp": "The algorithm only allocates a constant number of scalar index and temporary variables (left, right, temp), independent of array size n, so auxiliary space is O(1)."
    }
]

SHORT_QS = [
    "Define an algorithm and state the five fundamental criteria that every valid algorithm must satisfy.",
    "Differentiate clearly between Apriori analysis and Aposteriori testing in algorithm evaluation.",
    "Explain the components of Space Complexity, distinguishing between fixed space and variable space requirements.",
    "State the formal mathematical definitions of Big O notation and Big Omega (Ω) notation.",
    "Define Big Theta (Θ) notation and explain why it is designated as an 'asymptotically tight bound'.",
    "Define Little-o notation. How does it strictly differ from Big O notation?",
    "Arrange the following standard functions in strictly increasing order of their asymptotic growth rates: n^2, log2(n), 2^n, n*log2(n), sqrt(n), n!, 1, n^3, log2(log2(n)).",
    "Explain the 'step count' method for computing the time complexity of an iterative loop.",
    "State the Master Theorem for solving divide-and-conquer recurrences of the form T(n) = a*T(n/b) + f(n).",
    "What is the recursion call stack, and how does the maximum recursion depth directly influence the space complexity of a recursive algorithm?"
]

LONG_QS = [
    "Provide an exhaustive discussion of the five characteristics of an algorithm (Input, Output, Definiteness, Finiteness, Effectiveness). Illustrate each characteristic with a concrete example and explain the standard pseudocode conventions used in algorithm specification.",
    "Explain in detail the mathematical framework for analyzing the Space Complexity of algorithms. Formulate the space complexity equation S(P) = c + Sp(I). Contrast the space complexities of an iterative array sum algorithm versus a recursive array sum algorithm with complete call stack memory diagrams.",
    "Explain the step count method and tabular frequency count method for analyzing iterative algorithms. Apply these methods to rigorously determine the exact step counts and asymptotic time complexity for: (a) n x n Matrix Addition, and (b) n x n Matrix Multiplication.",
    "Present a comprehensive comparative analysis of the five asymptotic notations: O, Ω, Θ, o, and ω. For each notation, provide: (a) The formal mathematical definition with quantification, (b) Graphical representation showing bounding curves and n0, and (c) Limit-based definitions.",
    "Explain the three standard techniques for solving recurrence relations: (a) Substitution Method, (b) Recursion Tree Method, and (c) Master Theorem. Solve T(n) = 2T(n/2) + n using all three methods to demonstrate consistency.",
    "Analyze the time complexity of iterative algorithms containing logarithmic and poly-logarithmic loops. Specifically derive the time complexity of: (a) while (i < n) { i *= 2; }, (b) while (i < n) { i *= k; }, and (c) for (int i = 2; i < n; i = i*i).",
    "Compare Apriori performance analysis with Aposteriori empirical measurement. Discuss the limitations of empirical profiling (clock resolution, CPU caching, OS multi-tasking) and explain why asymptotic analysis is the foundational standard for theoretical computer science.",
    "State and prove the three cases of the Master Theorem for divide-and-conquer recurrences of the form T(n) = a*T(n/b) + f(n). Explain the 'polynomial gap' condition and provide examples where the Master Theorem cannot be applied.",
    "Explain the concept of Space-Time Trade-off in algorithm design. Provide two real-world algorithmic examples where execution time is significantly reduced at the expense of additional auxiliary memory.",
    "State and formally prove the following properties of asymptotic notations: (a) Transitivity of Big O, (b) Reflexivity of Big Theta, and (c) Transpose Symmetry between Big O and Big Omega."
]

ALGO_QS = [
    "Write an algorithm and complete pseudocode for Linear Search on an array A[1..n] searching for key x. Determine the exact step count for each line and derive the Best, Worst, and Average case time complexities.",
    "Write the recursive algorithm and pseudocode for Binary Search on a sorted array A[low..high] searching for target x. Formulate the recurrence relation for successful and unsuccessful search, and solve it using the substitution method.",
    "Develop the complete algorithm and structured pseudocode for computing the product of two n x n matrices A and B, storing the result in matrix C. Derive the step count of each loop level and state the overall space and time complexity.",
    "Write the recursive pseudocode for computing the nth Fibonacci number F(n). Draw the complete recursion tree for F(5), derive its exponential time complexity O(2^n), and then write an optimal iterative algorithm that computes F(n) in O(n) time and O(1) auxiliary space.",
    "Write the recursive algorithm and pseudocode for the classic Tower of Hanoi problem with n disks moved from source peg A to destination peg C using auxiliary peg B. Formulate the recurrence relation, trace all disk movements for n = 3, and prove its time complexity is O(2^n)."
]

NUM_QS = [
    "Solve the recurrence relation T(n) = 3T(n/4) + n*log2(n) using the Master Theorem. Show all intermediate comparisons between f(n) and n^(log_b(a)).",
    "Solve the recurrence relation T(n) = 2T(n/2) + n^2 using the Recursion Tree Method. Compute the work done at each level, find the total tree depth, sum the geometric progression, and state the exact Big-Theta bound.",
    "Calculate the exact frequency count and asymptotic time complexity of the innermost statement 'x = x + 1' in the following triply nested loop:\nfor (int i = 1; i <= n; i++) {\n    for (int j = 1; j <= i; j++) {\n        for (int k = 1; k <= j; k++) {\n            x = x + 1;\n        }\n    }\n}",
    "Find the positive constants c1, c2, and n0 such that the function f(n) = 7n^3 + 5n^2 - 3n + 12 satisfies the formal definition of c1*n^3 <= f(n) <= c2*n^3 for all n >= n0, thereby proving that f(n) = Θ(n^3).",
    "Analyze the recurrence relation T(n) = 4T(n/2) + n*sqrt(n). Evaluate log_b(a), compare n^(log_b(a)) with f(n), identify the appropriate Master Theorem case, and determine the asymptotic bound T(n)."
]

MCQ_SOLUTIONS = [
    ("C", "Compilation is not an algorithmic criterion. The five classic criteria formulated by Horowitz, Sahni, and Knuth are Input (>= 0 inputs), Output (>= 1 output), Definiteness (unambiguous steps), Finiteness (terminates after finite steps), and Effectiveness (basic feasible operations)."),
    ("B", "Apriori analysis is a theoretical, machine-independent evaluation performed prior to code execution. It expresses execution time as an asymptotic growth function of input size n, independent of hardware architecture, clock speed, or compiler settings."),
    ("C", "In S(P) = c + Sp(I), c represents the fixed space (instruction space, scalar variables, constants), while Sp(I) represents the variable space requirements that depend on the instance characteristics of input I (e.g., dynamic allocations, recursive stack frames)."),
    ("B", "In a recursive procedure, each active recursive call allocates one activation record (stack frame) of constant size c on the call stack. For a recursion tree of maximum depth d, at most d activation records reside on the stack simultaneously, giving O(d) call stack space."),
    ("C", "For each iteration of the outer loop i (from 1 to n), the inner loop runs i times. The total execution count is the arithmetic series sum_{i=1}^n i = 1 + 2 + ... + n = n(n + 1) / 2 = (n^2 + n) / 2."),
    ("B", "By definition, f(n) = O(g(n)) means that g(n) is an asymptotic upper bound for f(n): there exist positive constants c > 0 and n0 >= 1 such that f(n) <= c * g(n) for all n >= n0."),
    ("C", "Big-Omega (Ω) notation defines an asymptotic lower bound: f(n) = Ω(g(n)) asserts that there exist positive constants c > 0 and n0 >= 1 such that f(n) >= c * g(n) for all n >= n0. It guarantees that the algorithm takes at least this much time."),
    ("A", "Big-Theta (Θ) defines an asymptotically tight bound. By theorem, f(n) = Θ(g(n)) if and only if f(n) = O(g(n)) AND f(n) = Ω(g(n)). This means f(n) is bounded from above and below by constant multiples of g(n)."),
    ("C", "Little-o notation f(n) = o(g(n)) denotes a strict/loose upper bound. Formally, lim_{n -> inf} [f(n) / g(n)] = 0. Unlike Big-O, f(n) cannot grow at the same asymptotic rate as g(n)."),
    ("A", "The correct hierarchy of asymptotic growth rates from lowest to highest is: 1 (constant) < log n (logarithmic) < sqrt(n) (sublinear) < n (linear) < n log n (linearithmic) < n^2 (quadratic) < 2^n (exponential) < n! (factorial)."),
    ("B", "The loop variable i starts at 1 and doubles in each iteration: i = 1, 2, 4, 8, ..., 2^k. The loop terminates when 2^k >= n, which yields k = ceil(log_2(n)). Thus, the loop executes O(log_2 n) times."),
    ("C", "The variable i is squared in each iteration: i_0 = 2, i_1 = 2^2, i_2 = (2^2)^2 = 2^(2^2), ..., i_k = 2^(2^k). The loop terminates when 2^(2^k) >= n, which gives 2^k >= log_2(n) => k = log_2(log_2(n)). Thus, the time complexity is O(log_2(log_2 n))."),
    ("B", "For T(n) = 2T(n/2) + n, we have a = 2, b = 2, and f(n) = n. Here n^(log_b(a)) = n^(log_2(2)) = n^1 = n. Since f(n) = Θ(n^(log_b(a))) = Θ(n), this matches Case 2 of the Master Theorem with k = 0, giving T(n) = Θ(n^(log_b(a)) * log n) = Θ(n log n)."),
    ("B", "Expanding by substitution: T(n) = T(n-1) + 1 = T(n-2) + 1 + 1 = ... = T(1) + (n - 1)*1. Given T(1) = 1, we obtain T(n) = 1 + n - 1 = n. Hence, T(n) = O(n)."),
    ("C", "Transitivity is the property asserting that if relation R holds from A to B and from B to C, it holds from A to C. For Big-O: f(n) <= c1*g(n) and g(n) <= c2*h(n) implies f(n) <= (c1*c2)*h(n), so f(n) = O(h(n)).")
]

FITB_SOLUTIONS = [
    "Definiteness (each instruction must be clear, unambiguous, and precisely defined).",
    "Call stack (or Activation Record / Recursion Stack).",
    "0 (zero), indicating that f(n) becomes insignificant relative to g(n) as n -> infinity.",
    "floor(log_3(n)) + 1 times (i takes values 3^0, 3^1, 3^2, ..., up to the largest power <= n).",
    "Θ(n^(log_b(a)) * log n) [Master Theorem Case 2 for k = 0]."
]

TF_SOLUTIONS = [
    ("False", "The Finiteness criterion dictates that for every input instance, the algorithm must execute a finite number of operations and eventually terminate. An endless procedure is not an algorithm."),
    ("True", "By transpose symmetry of asymptotic notations, f(n) <= c*g(n) for all n >= n0 is mathematically equivalent to g(n) >= (1/c)*f(n) for all n >= n0, meaning g(n) = Ω(f(n))."),
    ("False", "Aposteriori analysis is empirical benchmarking on actual hardware and is heavily dependent on CPU, compiler, and OS. Apriori analysis is the theoretical, machine-independent approach."),
    ("False", "Little-o represents a strict upper bound where lim_{n->inf} f(n)/g(n) = 0. If f(n) = Θ(g(n)), the ratio tends to a positive constant c > 0, so f(n) is in O(g(n)) but NOT in o(g(n))."),
    ("True", "An in-place reversal only swaps elements using two indices (low and high) and a temporary variable. Since no dynamic memory or recursive stack frames are created, auxiliary space is O(1).")
]

SHORT_SOLUTIONS = [
    "An algorithm is a finite sequence of well-defined, unambiguous instructions to solve a specific problem. According to Horowitz and Sahni, every algorithm must satisfy five criteria: (1) Input: Zero or more externally supplied quantities; (2) Output: At least one generated quantity; (3) Definiteness: Each instruction must be clear and unambiguous; (4) Finiteness: The algorithm must terminate after a finite number of steps; (5) Effectiveness: Each instruction must be basic enough to be carried out in finite time.",
    "Apriori analysis is a theoretical, machine-independent evaluation performed before coding, measuring time complexity as an asymptotic function of input size n. Aposteriori testing is an empirical, machine-dependent measurement performed after implementation by running the compiled program on specific hardware with concrete inputs, measuring CPU clock time and memory consumption.",
    "Space Complexity S(P) of a program P is the total memory required to execute to completion. It consists of two components: S(P) = c + Sp(I). The Fixed Space Requirement (c) includes code/instruction space, simple scalar variables, and constants. The Variable Space Requirement (Sp(I)) depends on input instance characteristics I, including dynamically allocated memory and recursive call stack frames.",
    "Big O: f(n) = O(g(n)) if there exist positive constants c > 0 and n0 >= 1 such that f(n) <= c * g(n) for all n >= n0. It represents an asymptotic upper bound. Big Omega: f(n) = Ω(g(n)) if there exist positive constants c > 0 and n0 >= 1 such that f(n) >= c * g(n) for all n >= n0. It represents an asymptotic lower bound.",
    "Big Theta: f(n) = Θ(g(n)) if there exist positive constants c1 > 0, c2 > 0, and n0 >= 1 such that c1 * g(n) <= f(n) <= c2 * g(n) for all n >= n0. It is designated as an 'asymptotically tight bound' because g(n) bounds f(n) from both above and below by constant factors for all sufficiently large n, meaning f(n) and g(n) grow at identical rates.",
    "Little-o notation f(n) = o(g(n)) defines a strict (non-tight) upper bound such that for ANY positive constant c > 0, there exists n0 >= 1 such that f(n) < c * g(n) for all n >= n0, or equivalently lim_{n -> inf} [f(n) / g(n)] = 0. It differs from Big-O because Big-O allows f(n) to grow at the same rate as g(n) (e.g., 2n = O(n)), whereas Little-o strictly forbids equal growth rates (2n is NOT o(n), but 2n = o(n^2)).",
    "The strictly increasing order of asymptotic growth is: 1 < log2(log2(n)) < log2(n) < sqrt(n) < n*log2(n) < n^2 < n^3 < 2^n < n!. (Note: for n >= 16, sqrt(n) grows faster than log n, and n*log n grows strictly between n and n^2).",
    "The step count method determines algorithm execution time by counting the number of basic computational steps executed as a function of input size. A step is defined as an elementary operation that executes in time independent of instance characteristics. For an iterative loop, the step count is obtained by multiplying the number of times each statement executes (its frequency count) by the number of steps required per execution, and summing over all statements.",
    "For recurrences of the form T(n) = a*T(n/b) + f(n) with a >= 1, b > 1: (1) If f(n) = O(n^(log_b(a) - eps)) for eps > 0, then T(n) = Θ(n^(log_b(a))); (2) If f(n) = Θ(n^(log_b(a)) * log^k(n)) for k >= 0, then T(n) = Θ(n^(log_b(a)) * log^(k+1)(n)); (3) If f(n) = Ω(n^(log_b(a) + eps)) for eps > 0 and regularity condition a*f(n/b) <= c*f(n) holds for c < 1, then T(n) = Θ(f(n)).",
    "The recursion call stack is the runtime memory structure that stores activation records (stack frames) for active function invocations, including parameters, local variables, and return addresses. The maximum recursion depth (the length of the longest path from root to leaf in the recursion tree) determines the peak number of frames coexisting on the stack. Thus, call stack space complexity is directly proportional to maximum recursion depth: Space = O(depth)."
]

LONG_SOLUTIONS = [
    """1. Five Characteristics of an Algorithm:
(a) Input: An algorithm accepts zero or more externally supplied quantities. Example: An algorithm generating prime numbers up to N requires one input (N); an algorithm generating the first 10 Fibonacci numbers requires zero inputs.
(b) Output: An algorithm must produce at least one result that has a specified relationship to the inputs. Example: A sorting algorithm takes an unsorted array and outputs a sorted permutation.
(c) Definiteness: Each instruction must be clear, unambiguous, and well-defined. Arithmetic expressions like 'x = 5 / 0' or 'choose a random number' without defined distribution violate definiteness.
(d) Finiteness: For all valid problem instances, the algorithm must terminate after a finite number of discrete computational steps. An infinite loop violates finiteness.
(e) Effectiveness: Every operation must be sufficiently elementary that it can, in principle, be executed exactly by a human using paper and pencil in a finite duration.

2. Standard Pseudocode Conventions:
- Compound statements are delimited by braces { } or indentation.
- Assignment uses the '<-' or '=' symbol.
- Control flow employs standard structured constructs: if-then-else, while, for, and repeat-until.
- Array indexing is indicated with square brackets A[1..n] or A[0..n-1].
- Procedures are declared with algorithm headers: Algorithm Name(parameters). Parameter passing is call-by-value for scalars and call-by-reference for arrays.
- Comments are denoted with // or /* */.""",

    """1. Space Complexity Model:
The total space required by an algorithm P running on instance I is:
S(P) = c + Sp(I)
where 'c' is the Fixed Space Requirement (constant independent of input size, comprising compiled machine instructions, simple scalar variables, and constants) and 'Sp(I)' is the Variable Space Requirement (dynamic allocations, referenced arrays, and call stack frames).

2. Iterative Array Sum Analysis:
Algorithm IterativeSum(A, n) {
    s = 0;                     // 1 scalar variable
    for i = 1 to n do          // 1 loop index variable
        s = s + A[i];
    return s;
}
- Fixed Space: Code space + scalar variables (s, i, n, pointer to A).
- Variable Space Sp(I): 0 auxiliary bytes (array A is input reference).
- Total Auxiliary Space Complexity: S(n) = O(1) (constant space).

3. Recursive Array Sum Analysis:
Algorithm RecursiveSum(A, n) {
    if (n <= 0) return 0;
    return RecursiveSum(A, n - 1) + A[n];
}
- Each recursive call creates a new stack frame storing parameter 'n', return address, and return value.
- When n = 4, the call stack holds frames for RecursiveSum(A, 4), RecursiveSum(A, 3), RecursiveSum(A, 2), RecursiveSum(A, 1), RecursiveSum(A, 0).
- Maximum stack depth is n + 1.
- Total Auxiliary Space Complexity: S(n) = (n + 1) * frame_size = O(n) (linear space).
Conclusion: The recursive version incurs an O(n) memory penalty due to the runtime call stack.""",

    """Step Count and Tabular Frequency Count Method:

1. Case (a): n x n Matrix Addition:
Algorithm MatrixAdd(A, B, C, n) {
    Line 1: for i = 1 to n do             // Steps/exec: 1, Executions: n + 1, Total: n + 1
    Line 2:     for j = 1 to n do         // Steps/exec: 1, Executions: n*(n + 1), Total: n^2 + n
    Line 3:         C[i, j] = A[i, j] + B[i, j]; // Steps/exec: 1, Executions: n*n, Total: n^2
}
Total Step Count T(n) = (n + 1) + (n^2 + n) + n^2 = 2n^2 + 2n + 1.
Asymptotic Time Complexity: T(n) = Θ(n^2).
Space Complexity: O(1) auxiliary space beyond the input/output matrices.

2. Case (b): n x n Matrix Multiplication:
Algorithm MatrixMultiply(A, B, C, n) {
    Line 1: for i = 1 to n do                 // Executions: n + 1
    Line 2:     for j = 1 to n do             // Executions: n*(n + 1) = n^2 + n
    Line 3:         C[i, j] = 0;              // Executions: n*n = n^2
    Line 4:         for k = 1 to n do         // Executions: n*n*(n + 1) = n^3 + n^2
    Line 5:             C[i, j] = C[i, j] + A[i, k] * B[k, j]; // Executions: n*n*n = n^3
}
Total Step Count T(n) = (n + 1) + (n^2 + n) + n^2 + (n^3 + n^2) + n^3 = 2n^3 + 3n^2 + 2n + 1.
Asymptotic Time Complexity: T(n) = Θ(n^3).
Conclusion: Matrix addition requires quadratic time Θ(n^2), while standard matrix multiplication requires cubic time Θ(n^3).""",

    """Comparative Analysis of Five Asymptotic Notations:

1. Big O Notation (Asymptotic Upper Bound):
- Formal Definition: f(n) = O(g(n)) iff exists c > 0, n0 >= 1 such that 0 <= f(n) <= c*g(n) for all n >= n0.
- Limit Definition: lim_{n->inf} [f(n) / g(n)] < infinity (can be 0 or constant c).
- Meaning: Worst-case ceiling on the growth rate.

2. Big Omega Notation (Asymptotic Lower Bound):
- Formal Definition: f(n) = Ω(g(n)) iff exists c > 0, n0 >= 1 such that f(n) >= c*g(n) >= 0 for all n >= n0.
- Limit Definition: lim_{n->inf} [f(n) / g(n)] > 0 (can be constant c or infinity).
- Meaning: Best-case floor on the growth rate.

3. Big Theta Notation (Asymptotically Tight Bound):
- Formal Definition: f(n) = Θ(g(n)) iff exists c1, c2 > 0, n0 >= 1 such that c1*g(n) <= f(n) <= c2*g(n) for all n >= n0.
- Theorem: f(n) = Θ(g(n)) <=> f(n) = O(g(n)) AND f(n) = Ω(g(n)).
- Limit Definition: lim_{n->inf} [f(n) / g(n)] = L, where 0 < L < infinity.
- Meaning: Exact growth rate rate-matched within constant factors.

4. Little-o Notation (Strict Upper Bound):
- Formal Definition: f(n) = o(g(n)) iff for ALL c > 0, exists n0 >= 1 such that f(n) < c*g(n) for all n >= n0.
- Limit Definition: lim_{n->inf} [f(n) / g(n)] = 0.
- Meaning: f(n) grows strictly slower than g(n); equal growth is disallowed.

5. Little-omega Notation (Strict Lower Bound):
- Formal Definition: f(n) = ω(g(n)) iff for ALL c > 0, exists n0 >= 1 such that f(n) > c*g(n) for all n >= n0.
- Limit Definition: lim_{n->inf} [f(n) / g(n)] = infinity.
- Meaning: f(n) grows strictly faster than g(n).""",

    """Techniques for Solving Recurrence Relations for T(n) = 2T(n/2) + n, T(1) = 1:

Method 1: Substitution (Expansion) Method:
T(n) = 2T(n/2) + n
     = 2[2T(n/4) + n/2] + n = 4T(n/4) + 2n
     = 4[2T(n/8) + n/4] + 2n = 8T(n/8) + 3n
After k substitutions: T(n) = 2^k * T(n / 2^k) + k * n.
Set n / 2^k = 1 => 2^k = n => k = log2(n).
T(n) = n * T(1) + log2(n) * n = n(1) + n * log2(n) = n * log2(n) + n.
Asymptotically: T(n) = Θ(n log n).

Method 2: Recursion Tree Method:
- Level 0: Root does work n. Size = n.
- Level 1: 2 subproblems of size n/2. Work = 2 * (n/2) = n.
- Level 2: 4 subproblems of size n/4. Work = 4 * (n/4) = n.
- Level i: 2^i subproblems of size n/(2^i). Work = 2^i * (n / 2^i) = n.
- Last level: Level k where n/(2^k) = 1 => k = log2(n).
Total levels = log2(n) + 1.
Total work = sum_{i=0}^{log2(n)} n = n * (log2(n) + 1) = n * log2(n) + n = Θ(n log n).

Method 3: Master Theorem:
Form: T(n) = a*T(n/b) + f(n), where a = 2, b = 2, f(n) = n.
Compute n^(log_b(a)) = n^(log_2(2)) = n^1 = n.
Compare f(n) with n^(log_b(a)): f(n) = n = Θ(n^(log_b(a))).
This matches Case 2 of Master Theorem with k = 0:
T(n) = Θ(n^(log_b(a)) * log^(k+1)(n)) = Θ(n * log n).
All three methods consistently yield Θ(n log n).""",

    """Analysis of Logarithmic and Poly-logarithmic Loops:

Case (a): while (i < n) { i = i * 2; } with initial i = 1:
- Iteration 0: i = 1 = 2^0
- Iteration 1: i = 2 = 2^1
- Iteration 2: i = 4 = 2^2
- Iteration k: i = 2^k
Termination condition: 2^k >= n => k = ceil(log2(n)).
Time Complexity: T(n) = Θ(log n).

Case (b): while (i < n) { i = i * k; } with initial i = 1 and constant base k > 1:
- After m iterations, i = k^m.
- Loop terminates when k^m >= n => m = ceil(log_k(n)) = ceil(ln(n) / ln(k)).
- Since k is a constant, log_k(n) = (1 / log2(k)) * log2(n) = c * log2(n).
Time Complexity: T(n) = Θ(log n).

Case (c): for (int i = 2; i < n; i = i * i):
- Iteration 0: i = 2 = 2^(2^0)
- Iteration 1: i = 2^2 = 4 = 2^(2^1)
- Iteration 2: i = 4^2 = 16 = 2^(2^2)
- Iteration 3: i = 16^2 = 256 = 2^(2^3)
- Iteration m: i = 2^(2^m)
Termination condition: 2^(2^m) >= n.
Taking log base 2 of both sides: 2^m >= log2(n).
Taking log base 2 again: m >= log2(log2(n)).
Time Complexity: T(n) = Θ(log(log n)).
Conclusion: Squaring the loop index produces double-logarithmic time complexity, which grows extremely slowly (for n = 4,294,967,296, log(log n) is approximately 5).""",

    """Apriori Analysis versus Aposteriori Measurement:

1. Detailed Comparison:
- Definition: Apriori is theoretical pre-implementation evaluation; Aposteriori is empirical benchmarking of compiled code on concrete hardware.
- Metric: Apriori measures operations as a function of n (step counts, asymptotic orders); Aposteriori measures physical CPU seconds, clock ticks, and resident memory in bytes.
- Dependency: Apriori is hardware-independent and compiler-independent; Aposteriori depends heavily on processor architecture, clock frequency, cache sizes, memory bus speed, compiler optimization (-O2, -O3), and operating system scheduling.
- Scope: Apriori evaluates all possible inputs of size n (best, worst, average); Aposteriori only evaluates the specific sample inputs tested.

2. Flaws and Limitations of Empirical Measurement:
(a) Hardware Variance: A poorly designed O(n^2) algorithm may run faster than an O(n log n) algorithm on small inputs due to small constant factors, masking asymptotic inefficiency.
(b) Clock Resolution: System timer resolution limitations prevent accurate measurement of fast operations.
(c) Operating System Jitter: Background daemon processes, page faults, CPU frequency scaling (thermal throttling), and cache contention distort execution timings.
(d) Incomplete Input Space: Testing cannot exhaustively cover all edge-case inputs.

3. Why Asymptotic Analysis is the Gold Standard:
Asymptotic analysis isolates the intrinsic scaling efficiency of the algorithmic strategy from incidental hardware artifacts, allowing computer scientists to mathematically prove whether an algorithm will remain tractable as data volumes scale to millions of elements.""",

    """Master Theorem: Proof, Cases, and Limitations:

Formulation: T(n) = a*T(n/b) + f(n), where a >= 1 (number of subproblems), b > 1 (subproblem reduction factor), and f(n) is the cost of dividing and combining.

Case 1 (Leaf-Heavy / Subproblem-Dominated):
- Condition: f(n) = O(n^(log_b(a) - eps)) for some constant eps > 0.
- Work at the leaf level n^(log_b(a)) dominates the cost f(n) at the root by a polynomial factor n^eps.
- Solution: T(n) = Θ(n^(log_b(a))).
- Example: T(n) = 8T(n/2) + 1000n^2. Here a=8, b=2 => n^(log_2(8)) = n^3. f(n) = n^2 = O(n^(3 - 1)). Thus T(n) = Θ(n^3).

Case 2 (Balanced Work):
- Condition: f(n) = Θ(n^(log_b(a)) * log^k(n)) for some k >= 0.
- Work is evenly distributed across all log_b(n) levels of the recursion tree.
- Solution: T(n) = Θ(n^(log_b(a)) * log^(k+1)(n)).
- Example: T(n) = 2T(n/2) + n. Here a=2, b=2 => n^1 = n. f(n) = n (k = 0). T(n) = Θ(n log n).

Case 3 (Root-Heavy / Combine-Dominated):
- Condition: f(n) = Ω(n^(log_b(a) + eps)) for some eps > 0, AND regularity condition a*f(n/b) <= c*f(n) holds for some c < 1 for all sufficiently large n.
- Solution: T(n) = Θ(f(n)).
- Example: T(n) = T(n/2) + n^2. Here a=1, b=2 => n^0 = 1. f(n) = n^2 = Ω(n^(0+2)). Regularity: 1*(n/2)^2 = n^2/4 <= (1/4)*n^2 (c = 1/4 < 1). T(n) = Θ(n^2).

Where Master Theorem Fails:
1. Non-polynomial gap: T(n) = 2T(n/2) + n log n. Here n^(log_2(2)) = n. f(n) / n = log n, which grows slower than any polynomial n^eps. Standard Master Theorem cannot be applied (requires extended Case 2: T(n) = Θ(n log^2 n)).
2. a is not constant: T(n) = n*T(n/2) + n.
3. b is not constant: T(n) = 2T(sqrt(n)) + log n.""",

    """Space-Time Trade-off in Algorithm Design:

1. Principle:
The Space-Time Trade-off principle states that an algorithm can often achieve faster execution time by consuming more memory, or conversely, conserve memory at the cost of slower execution time.

2. Real-World Case 1: Fibonacci Computation
- Approach A (Minimal Space, Exponential Time): Recursive Fibonacci requires O(n) call stack space but executes in T(n) = O(2^n) time due to massive redundant re-computation of subproblems.
- Approach B (Dynamic Programming Memoization): By allocating an array of size n to store previously computed terms (consuming O(n) memory), execution time drops dramatically to T(n) = O(n).
- Approach C (State Variables): By keeping only the last two computed terms, space is reduced to O(1) while maintaining O(n) time.

3. Real-World Case 2: Hash Tables vs Binary Search Trees
- Binary Search Tree: Uses O(n) space with no wasted slots, but requires O(log n) search time.
- Hash Table (Direct Addressing / Precomputed Lookup): Pre-allocates a large table of size M >> n (trading memory space). Achieves O(1) expected lookup time.

4. Real-World Case 3: Graph Representations
- Adjacency Matrix: Requires O(V^2) memory space, but can verify edge presence in O(1) time.
- Adjacency List: Conserves memory for sparse graphs requiring only O(V + E) space, but edge lookup requires O(degree(v)) time.""",

    """Mathematical Proofs of Asymptotic Properties:

1. Proof of Transitivity of Big O:
Theorem: If f(n) = O(g(n)) and g(n) = O(h(n)), then f(n) = O(h(n)).
Proof:
By definition of Big O:
Exists c1 > 0, n1 >= 1 such that f(n) <= c1 * g(n) for all n >= n1.
Exists c2 > 0, n2 >= 1 such that g(n) <= c2 * h(n) for all n >= n2.
Choose c3 = c1 * c2 and n0 = max(n1, n2).
For all n >= n0:
f(n) <= c1 * g(n) <= c1 * (c2 * h(n)) = (c1 * c2) * h(n) = c3 * h(n).
Since c3 > 0 and n0 >= 1, by definition f(n) = O(h(n)). Q.E.D.

2. Proof of Reflexivity of Big Theta:
Theorem: For any function f(n), f(n) = Θ(f(n)).
Proof:
We must find c1, c2 > 0 and n0 >= 1 such that:
c1 * f(n) <= f(n) <= c2 * f(n) for all n >= n0.
Choose c1 = 1, c2 = 1, and n0 = 1.
Then 1 * f(n) <= f(n) <= 1 * f(n) holds for all n >= 1.
Therefore, f(n) = Θ(f(n)). Q.E.D.

3. Proof of Transpose Symmetry between Big O and Big Omega:
Theorem: f(n) = O(g(n)) if and only if g(n) = Ω(f(n)).
Proof:
(Forward Direction):
Assume f(n) = O(g(n)). Then exists c > 0 and n0 >= 1 such that:
f(n) <= c * g(n) for all n >= n0.
Dividing both sides by c (since c > 0):
g(n) >= (1/c) * f(n) for all n >= n0.
Let c' = 1/c. Since c > 0, c' > 0.
Thus, g(n) >= c' * f(n) for all n >= n0, which is the exact definition of g(n) = Ω(f(n)).
(Reverse Direction):
Assume g(n) = Ω(f(n)). Then exists c > 0 and n0 >= 1 such that:
g(n) >= c * f(n) for all n >= n0 => f(n) <= (1/c) * g(n).
Setting c'' = 1/c proves f(n) = O(g(n)). Q.E.D."""
]

ALGO_SOLUTIONS = [
    """Algorithm LinearSearch(A, n, x)
// Input: Array A[1..n], size n, and target key x
// Output: Index of x if found; otherwise -1
1. i = 1;
2. while (i <= n) do {
3.     if (A[i] == x) then
4.         return i;            // Key found
5.     i = i + 1;
6. }
7. return -1;                   // Key not found

Step Count Analysis:
- Best Case: Target x is at index 1.
  Line 1 runs 1 time, Line 2 runs 1 time, Line 3 runs 1 time, Line 4 runs 1 time.
  Total steps = 4. Time Complexity = O(1).
- Worst Case: Target x is not in array or at index n.
  Line 1 runs 1 time; Line 2 runs n+1 times; Line 3 runs n times; Line 5 runs n times; Line 7 runs 1 time.
  Total steps = 1 + (n+1) + n + n + 1 = 3n + 3. Time Complexity = O(n).
- Average Case: Assuming uniform distribution, x is at index i with probability 1/n.
  Expected comparisons = (1/n) * sum_{i=1}^n i = (n + 1)/2. Time Complexity = O(n).
Space Complexity: O(1) auxiliary space.""",

    """Algorithm RecursiveBinarySearch(A, low, high, x)
// Input: Sorted array A[low..high], search boundaries low and high, target x
// Output: Index of target x, or -1 if absent
1. if (low > high) then
2.     return -1;                       // Base case: search space exhausted
3. mid = low + (high - low) / 2;        // Compute midpoint avoiding overflow
4. if (A[mid] == x) then
5.     return mid;                      // Base case: target found
6. else if (A[mid] > x) then
7.     return RecursiveBinarySearch(A, low, mid - 1, x);   // Search left half
8. else
9.     return RecursiveBinarySearch(A, mid + 1, high, x);  // Search right half

Recurrence Formulation:
- At each step, one midpoint comparison is made, reducing the problem size from n to n/2.
- Recurrence: T(n) = T(n/2) + c, with T(1) = d.
- Solving via Substitution:
  T(n) = T(n/2) + c = T(n/4) + 2c = T(n/8) + 3c = ... = T(n/2^k) + k*c.
  When n/2^k = 1 => k = log2(n).
  T(n) = T(1) + c * log2(n) = d + c * log2(n) = Θ(log n).
Space Complexity: O(log n) auxiliary stack space for recursion.""",

    """Algorithm MatrixMultiply(A, B, C, n)
// Input: Two n x n matrices A and B
// Output: Product matrix C = A x B of size n x n
1. for i = 1 to n do {
2.     for j = 1 to n do {
3.         C[i, j] = 0;
4.         for k = 1 to n do {
5.             C[i, j] = C[i, j] + A[i, k] * B[k, j];
6.         }
7.     }
8. }

Step-by-Step Derivation:
- Line 1: Executes n + 1 times.
- Line 2: Executes n * (n + 1) = n^2 + n times.
- Line 3: Executes n * n = n^2 times.
- Line 4: Executes n * n * (n + 1) = n^3 + n^2 times.
- Line 5: Executes n * n * n = n^3 times.
Total Steps T(n) = (n + 1) + (n^2 + n) + n^2 + (n^3 + n^2) + n^3 = 2n^3 + 3n^2 + 2n + 1.
Asymptotic Time Complexity: T(n) = Θ(n^3).
Auxiliary Space Complexity: O(1) auxiliary memory (excluding input and output matrices).""",

    """1. Recursive Fibonacci Pseudocode:
Algorithm FibRecursive(n) {
    if (n <= 0) return 0;
    if (n == 1) return 1;
    return FibRecursive(n - 1) + FibRecursive(n - 2);
}

2. Recursion Tree for FibRecursive(5):
                       F(5)
                   /          \\
               F(4)            F(3)
              /    \\          /    \\
           F(3)    F(2)      F(2)   F(1)
          /   \\   /   \\     /   \\
        F(2) F(1) F(1) F(0) F(1) F(0)
       /   \\
     F(1) F(0)
- Notice massive redundant calculations: F(3) is computed 2 times; F(2) is computed 3 times; F(1) is evaluated 5 times.
- Recurrence: T(n) = T(n-1) + T(n-2) + O(1) >= 2*T(n-2) => T(n) = Ω(2^(n/2)).
- Exact solution: T(n) = Θ(phi^n) where phi = (1 + sqrt(5))/2 approx 1.618 (Golden Ratio). Exponential time!

3. Optimal Iterative Algorithm (O(n) Time, O(1) Space):
Algorithm FibIterative(n) {
    if (n <= 0) return 0;
    if (n == 1) return 1;
    prev2 = 0; prev1 = 1;
    for i = 2 to n do {
        curr = prev1 + prev2;
        prev2 = prev1;
        prev1 = curr;
    }
    return curr;
}
Time Complexity: Θ(n). Space Complexity: Θ(1).""",

    """1. Recursive Tower of Hanoi Algorithm:
Algorithm TowerOfHanoi(n, source, destination, auxiliary)
// Moves n disks from source peg to destination peg using auxiliary peg
1. if (n == 1) then {
2.     print "Move disk 1 from " + source + " to " + destination;
3.     return;
4. }
5. TowerOfHanoi(n - 1, source, auxiliary, destination);
6. print "Move disk " + n + " from " + source + " to " + destination;
7. TowerOfHanoi(n - 1, auxiliary, destination, source);

2. Recurrence Relation:
T(n) = 2*T(n - 1) + 1, with base case T(1) = 1.
Expansion:
T(n) = 2T(n-1) + 1 = 2(2T(n-2) + 1) + 1 = 4T(n-2) + 2 + 1 = 2^k * T(n-k) + sum_{i=0}^{k-1} 2^i.
When k = n - 1:
T(n) = 2^(n-1) * T(1) + (2^(n-1) - 1) = 2^(n-1) + 2^(n-1) - 1 = 2^n - 1.
Time Complexity: Θ(2^n). Call Stack Space: Θ(n).

3. Exact Move Sequence for n = 3 (Source = A, Dest = C, Aux = B):
Total moves = 2^3 - 1 = 7:
Step 1: Move disk 1 from A to C
Step 2: Move disk 2 from A to B
Step 3: Move disk 1 from C to B
Step 4: Move disk 3 from A to C
Step 5: Move disk 1 from B to A
Step 6: Move disk 2 from B to C
Step 7: Move disk 1 from A to C"""
]

NUM_SOLUTIONS = [
    """Problem 1 Solution: T(n) = 3T(n/4) + n*log2(n)
Parameters: a = 3, b = 4, f(n) = n*log2(n).
Step 1: Compute n^(log_b(a)):
log_b(a) = log_4(3) = ln(3) / ln(4) approx 1.0986 / 1.3863 approx 0.7925.
Thus n^(log_b(a)) = n^0.7925.
Step 2: Compare f(n) with n^(log_b(a)):
f(n) = n * log2(n) = n^1 * log2(n).
Compare power of n: 1 > 0.7925.
Let eps = 1 - 0.7925 = 0.2075 > 0.
Then f(n) = Ω(n^(log_4(3) + 0.2075)).
Step 3: Check Regularity Condition for Master Theorem Case 3:
a * f(n/b) <= c * f(n) for some c < 1:
3 * f(n/4) = 3 * (n/4) * log2(n/4) = (3/4) * n * [log2(n) - 2] <= (3/4) * n * log2(n).
Setting c = 3/4 = 0.75 < 1, the condition holds for all n >= 4.
Conclusion: By Case 3 of the Master Theorem:
T(n) = Θ(f(n)) = Θ(n log n).""",

    """Problem 2 Solution: T(n) = 2T(n/2) + n^2, T(1) = 1 via Recursion Tree
Step 1: Construct tree level by level:
- Level 0: 1 node of size n. Work = n^2.
- Level 1: 2 nodes of size n/2. Work = 2 * (n/2)^2 = 2 * (n^2 / 4) = (1/2) * n^2.
- Level 2: 4 nodes of size n/4. Work = 4 * (n/4)^2 = 4 * (n^2 / 16) = (1/4) * n^2.
- Level i: 2^i nodes of size n / (2^i).
  Work at Level i = 2^i * [n / (2^i)]^2 = 2^i * [n^2 / 4^i] = (1 / 2^i) * n^2.
- Tree terminates when n / (2^k) = 1 => k = log2(n).
Step 2: Total work across all levels:
T(n) = sum_{i=0}^{log2(n)} (1 / 2^i) * n^2 = n^2 * sum_{i=0}^{log2(n)} (1/2)^i.
This is a decreasing geometric series with common ratio r = 1/2 < 1.
sum_{i=0}^{log2(n)} (1/2)^i = [1 - (1/2)^(log2(n) + 1)] / [1 - 1/2] = 2 * [1 - 1/(2n)] < 2.
Thus T(n) = n^2 * 2 = 2n^2 - n = Θ(n^2).
The work is root-dominated, yielding T(n) = Θ(n^2).""",

    """Problem 3 Solution: Frequency count of 'x = x + 1' in triply nested loop:
Outer loop: i ranges from 1 to n.
Middle loop: j ranges from 1 to i.
Inner loop: k ranges from 1 to j.
Total executions S = sum_{i=1}^n sum_{j=1}^i sum_{k=1}^j 1
                   = sum_{i=1}^n sum_{j=1}^i j
Using standard sum of first i integers: sum_{j=1}^i j = i(i + 1) / 2 = (1/2) * (i^2 + i).
Now sum over i from 1 to n:
S = (1/2) * [ sum_{i=1}^n i^2 + sum_{i=1}^n i ]
  = (1/2) * [ (n(n + 1)(2n + 1) / 6) + (n(n + 1) / 2) ]
  = (1/2) * n(n + 1) * [ (2n + 1)/6 + 3/6 ]
  = (1/2) * n(n + 1) * (2n + 4) / 6
  = (1/12) * n(n + 1)(2)(n + 2)
  = (1/6) * n(n + 1)(n + 2)
  = (n^3 + 3n^2 + 2n) / 6.
Exact Frequency Count: (n^3 + 3n^2 + 2n) / 6.
Asymptotic Time Complexity: Θ(n^3).""",

    """Problem 4 Solution: Prove f(n) = 7n^3 + 5n^2 - 3n + 12 is Θ(n^3)
Definition of Θ(n^3): There exist positive constants c1, c2 > 0 and n0 >= 1 such that:
c1 * n^3 <= 7n^3 + 5n^2 - 3n + 12 <= c2 * n^3 for all n >= n0.

Step 1: Finding upper bound constant c2:
For all n >= 1:
f(n) = 7n^3 + 5n^2 - 3n + 12
     <= 7n^3 + 5n^3 + 12n^3   (since 5n^2 <= 5n^3 and 12 <= 12n^3 for n >= 1, and -3n < 0)
     <= (7 + 5 + 12) * n^3 = 24 * n^3.
Thus, c2 = 24 for all n >= 1.

Step 2: Finding lower bound constant c1:
f(n) = 7n^3 + 5n^2 - 3n + 12
     >= 7n^3 - 3n             (since 5n^2 >= 0 and 12 >= 0)
     >= 7n^3 - n^3 = 6n^3     (for n >= 2, 3n <= n^3 since 3 <= n^2).
Thus, c1 = 6 for all n >= 2.

Step 3: Synthesis:
Choose c1 = 6, c2 = 24, and n0 = 2.
For all n >= 2:
6 * n^3 <= 7n^3 + 5n^2 - 3n + 12 <= 24 * n^3.
Therefore, by formal definition, f(n) = Θ(n^3). Q.E.D.""",

    """Problem 5 Solution: T(n) = 4T(n/2) + n*sqrt(n)
Parameters: a = 4, b = 2, f(n) = n*sqrt(n) = n^(1.5).
Step 1: Compute n^(log_b(a)):
log_b(a) = log_2(4) = 2.
Thus n^(log_b(a)) = n^2.
Step 2: Compare f(n) with n^(log_b(a)):
f(n) = n^1.5.
Compare powers: 1.5 < 2.
The difference eps = 2 - 1.5 = 0.5 > 0.
Thus f(n) = O(n^(log_b(a) - 0.5)) = O(n^(2 - 0.5)) = O(n^1.5).
Step 3: Master Theorem Selection:
This matches Case 1 of the Master Theorem (subproblem-dominated / leaf-dominated).
Conclusion:
T(n) = Θ(n^(log_b(a))) = Θ(n^2).
The work done by the leaf level subproblems dominates the combine step n^(1.5)."""
]
