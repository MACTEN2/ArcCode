from sqlalchemy.orm import Session

from app.models import Category, Difficulty, Problem, StudyModule

PROBLEMS: list[dict] = [
    {
        "slug": "two-sum",
        "title": "Two Sum",
        "difficulty": Difficulty.EASY,
        "category": Category.ARRAYS,
        "description": (
            "Given an array of integers nums and an integer target, return the "
            "indices of the two numbers that add up to target."
        ),
        "visual_metaphor_prompt": (
            "A treasure hunter pairing coins from a chest that sum to a magic number."
        ),
    },
    {
        "slug": "valid-anagram",
        "title": "Valid Anagram",
        "difficulty": Difficulty.EASY,
        "category": Category.ARRAYS,
        "description": (
            "Given two strings s and t, return True if t is an anagram of s, and "
            "False otherwise."
        ),
        "visual_metaphor_prompt": "Two rune tablets being checked for matching letter fragments.",
    },
    {
        "slug": "contains-duplicate",
        "title": "Contains Duplicate",
        "difficulty": Difficulty.EASY,
        "category": Category.ARRAYS,
        "description": (
            "Given an integer array nums, return True if any value appears at "
            "least twice, and False if every element is distinct."
        ),
        "visual_metaphor_prompt": "A goblin scanning a hoard of coins for a counterfeit duplicate.",
    },
    {
        "slug": "best-time-to-buy-sell-stock",
        "title": "Best Time to Buy and Sell Stock",
        "difficulty": Difficulty.EASY,
        "category": Category.ARRAYS,
        "description": (
            "Given an array prices where prices[i] is the price on day i, return "
            "the maximum profit from buying on one day and selling on a later day."
        ),
        "visual_metaphor_prompt": "A merchant charting the best day to buy and sell enchanted gems.",
    },
    {
        "slug": "maximum-subarray",
        "title": "Maximum Subarray",
        "difficulty": Difficulty.MEDIUM,
        "category": Category.ARRAYS,
        "description": (
            "Given an integer array nums, find the contiguous subarray with the "
            "largest sum, and return that sum."
        ),
        "visual_metaphor_prompt": "A prospector finding the richest unbroken vein of gold in a mine wall.",
    },
    {
        "slug": "product-of-array-except-self",
        "title": "Product of Array Except Self",
        "difficulty": Difficulty.MEDIUM,
        "category": Category.ARRAYS,
        "description": (
            "Given an integer array nums, return an array where each element is "
            "the product of all other elements, without using division."
        ),
        "visual_metaphor_prompt": "A wizard multiplying every crystal's power except the one in hand.",
    },
    {
        "slug": "trapping-rain-water",
        "title": "Trapping Rain Water",
        "difficulty": Difficulty.HARD,
        "category": Category.ARRAYS,
        "description": (
            "Given an array height representing an elevation map, return how much "
            "rainwater it can trap after raining."
        ),
        "visual_metaphor_prompt": "A flood filling the gaps between jagged mountain peaks after a storm.",
    },
    {
        "slug": "reverse-linked-list",
        "title": "Reverse Linked List",
        "difficulty": Difficulty.EASY,
        "category": Category.LINKED_LISTS,
        "description": "Given the head of a singly linked list, reverse it and return the new head.",
        "visual_metaphor_prompt": "A chain of torches being turned to face the opposite direction.",
    },
    {
        "slug": "merge-two-sorted-lists",
        "title": "Merge Two Sorted Lists",
        "difficulty": Difficulty.MEDIUM,
        "category": Category.LINKED_LISTS,
        "description": (
            "Given the heads of two sorted linked lists, merge them into one "
            "sorted linked list and return its head."
        ),
        "visual_metaphor_prompt": "Two lines of marching soldiers weaving into a single ranked column.",
    },
    {
        "slug": "maximum-depth-of-binary-tree",
        "title": "Maximum Depth of Binary Tree",
        "difficulty": Difficulty.EASY,
        "category": Category.TREES,
        "description": (
            "Given the root of a binary tree, return its maximum depth (the "
            "number of nodes along the longest path from root to a leaf)."
        ),
        "visual_metaphor_prompt": "An adventurer measuring how many floors deep a dungeon tower goes.",
    },
    {
        "slug": "invert-binary-tree",
        "title": "Invert Binary Tree",
        "difficulty": Difficulty.EASY,
        "category": Category.TREES,
        "description": "Given the root of a binary tree, invert it and return its root.",
        "visual_metaphor_prompt": "A mirror spell flipping every branch of an ancient tree left to right.",
    },
    {
        "slug": "diameter-of-binary-tree",
        "title": "Diameter of Binary Tree",
        "difficulty": Difficulty.MEDIUM,
        "category": Category.TREES,
        "description": (
            "Given the root of a binary tree, return the length (in edges) of "
            "the longest path between any two nodes in the tree."
        ),
        "visual_metaphor_prompt": "A cartographer measuring the longest road between two outposts in a forest.",
    },
]

STUDY_MODULES: list[dict] = [
    {
        "title": "Arrays 101",
        "data_structure_type": "Array",
        "conceptual_breakdown": (
            "## Arrays\n\n"
            "An array stores elements in contiguous memory, giving O(1) index access "
            "but O(n) insert/delete in the middle.\n\n"
            "### Common Patterns\n\n"
            "Two pointers, sliding windows, and prefix sums cover the majority of "
            "array problems you'll encounter.\n\n"
            "### Time Complexity\n\n"
            "- Access: O(1)\n- Search: O(n)\n- Insert/delete at end: O(1) amortized\n"
            "- Insert/delete at arbitrary index: O(n)"
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "What is the time complexity of accessing an array element by index?",
                    "options": ["O(1)", "O(n)", "O(log n)"],
                    "answer": "O(1)",
                },
                {
                    "question": "What is the time complexity of inserting an element at the beginning of an array?",
                    "options": ["O(1)", "O(n)", "O(log n)"],
                    "answer": "O(n)",
                },
            ]
        },
    },
    {
        "title": "Linked Lists 101",
        "data_structure_type": "Linked List",
        "conceptual_breakdown": (
            "## Linked Lists\n\n"
            "A linked list stores elements as nodes, each holding a value and a "
            "pointer to the next node. Unlike arrays, insertion and deletion at a "
            "known position is O(1), but random access is O(n) since you must walk "
            "the chain.\n\n"
            "### Common Patterns\n\n"
            "Slow/fast pointers, dummy head nodes, and in-place reversal are the "
            "bread and butter of linked list problems.\n\n"
            "### Time Complexity\n\n"
            "- Access by index: O(n)\n- Insert/delete at head: O(1)\n"
            "- Insert/delete at tail (no tail pointer): O(n)\n- Search: O(n)"
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "What is the time complexity of accessing the 5th element of a singly linked list?",
                    "options": ["O(1)", "O(n)", "O(log n)"],
                    "answer": "O(n)",
                },
                {
                    "question": "What is the time complexity of inserting a node at the head of a singly linked list?",
                    "options": ["O(1)", "O(n)", "O(log n)"],
                    "answer": "O(1)",
                },
            ]
        },
    },
    {
        "title": "Trees 101",
        "data_structure_type": "Tree",
        "conceptual_breakdown": (
            "## Trees\n\n"
            "A binary tree is a hierarchical structure where each node has at most "
            "two children, commonly called left and right. Traversals (pre-order, "
            "in-order, post-order, level-order) are the foundation for almost every "
            "tree problem.\n\n"
            "### Common Patterns\n\n"
            "Recursion mirrors a tree's structure naturally: solve the problem for "
            "the left and right subtrees, then combine the results at the current node.\n\n"
            "### Time Complexity (balanced BST)\n\n"
            "- Search: O(log n)\n- Insert: O(log n)\n- Delete: O(log n)\n"
            "- Worst case (unbalanced): O(n)"
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "Which traversal visits nodes level by level, top to bottom?",
                    "options": ["Pre-order", "In-order", "Level-order (BFS)"],
                    "answer": "Level-order (BFS)",
                },
                {
                    "question": "In a balanced binary search tree, what is the average time complexity of a search?",
                    "options": ["O(1)", "O(log n)", "O(n)"],
                    "answer": "O(log n)",
                },
            ]
        },
    },
    {
        "title": "Stacks 101",
        "data_structure_type": "Stack",
        "conceptual_breakdown": (
            "## Stacks\n\n"
            "A stack is a Last-In-First-Out (LIFO) structure: the most recently "
            "added element is the first one removed. Think of a stack of plates - "
            "you add and remove from the top.\n\n"
            "### Common Patterns\n\n"
            "Stacks power function call frames, undo/redo history, and expression "
            "parsing (matching parentheses, evaluating postfix expressions). The "
            "'monotonic stack' pattern solves next-greater-element problems in O(n).\n\n"
            "### Time Complexity\n\n"
            "- Push: O(1)\n- Pop: O(1)\n- Peek/Top: O(1)\n- Search: O(n)"
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "Which principle describes how a stack removes elements?",
                    "options": ["FIFO", "LIFO", "Random"],
                    "answer": "LIFO",
                },
                {
                    "question": "What is the time complexity of a push operation on a stack?",
                    "options": ["O(1)", "O(n)", "O(log n)"],
                    "answer": "O(1)",
                },
            ]
        },
    },
    {
        "title": "Queues 101",
        "data_structure_type": "Queue",
        "conceptual_breakdown": (
            "## Queues\n\n"
            "A queue is a First-In-First-Out (FIFO) structure: the earliest added "
            "element is the first removed. Think of a line at a checkout counter.\n\n"
            "### Common Patterns\n\n"
            "Queues drive breadth-first search (BFS), task scheduling, and "
            "producer-consumer pipelines. A deque (double-ended queue) allows O(1) "
            "insertion/removal from both ends, useful for sliding window problems.\n\n"
            "### Time Complexity\n\n"
            "- Enqueue: O(1)\n- Dequeue: O(1)\n- Peek/Front: O(1)\n- Search: O(n)"
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "Which principle describes how a queue removes elements?",
                    "options": ["FIFO", "LIFO", "Random"],
                    "answer": "FIFO",
                },
                {
                    "question": "Which graph traversal algorithm relies on a queue?",
                    "options": ["Breadth-first search", "Depth-first search", "Binary search"],
                    "answer": "Breadth-first search",
                },
            ]
        },
    },
    {
        "title": "Hash Tables 101",
        "data_structure_type": "Hash Table",
        "conceptual_breakdown": (
            "## Hash Tables\n\n"
            "A hash table maps keys to values using a hash function that converts a "
            "key into an array index, giving average O(1) lookup, insert, and "
            "delete. Collisions (two keys hashing to the same index) are handled "
            "with chaining or open addressing.\n\n"
            "### Common Patterns\n\n"
            "Use a hash table (Python dict/set) whenever you need fast membership "
            "checks or to count frequencies - it turns many O(n^2) brute-force "
            "solutions into O(n).\n\n"
            "### Time Complexity\n\n"
            "- Insert (average): O(1)\n- Lookup (average): O(1)\n"
            "- Delete (average): O(1)\n- Worst case (many collisions): O(n)"
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "What is the average time complexity of a hash table lookup?",
                    "options": ["O(1)", "O(n)", "O(log n)"],
                    "answer": "O(1)",
                },
                {
                    "question": "What happens when two different keys hash to the same index?",
                    "options": [
                        "A collision, handled by chaining or open addressing",
                        "The second key is silently dropped",
                        "The hash table doubles in size immediately",
                    ],
                    "answer": "A collision, handled by chaining or open addressing",
                },
            ]
        },
    },
    {
        "title": "Graphs 101",
        "data_structure_type": "Graph",
        "conceptual_breakdown": (
            "## Graphs\n\n"
            "A graph is a set of vertices (nodes) connected by edges. Graphs can be "
            "directed or undirected, weighted or unweighted, and are commonly "
            "stored as an adjacency list or adjacency matrix.\n\n"
            "### Common Patterns\n\n"
            "Depth-first search (DFS) explores as far as possible before "
            "backtracking; breadth-first search (BFS) explores level by level and "
            "finds shortest paths in unweighted graphs. Dijkstra's algorithm "
            "extends this to weighted graphs.\n\n"
            "### Time Complexity\n\n"
            "- DFS/BFS with adjacency list: O(V + E)\n"
            "- Adjacency matrix space: O(V^2)\n- Adjacency list space: O(V + E)"
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "Which traversal is typically used to find the shortest path in an unweighted graph?",
                    "options": ["Breadth-first search", "Depth-first search", "In-order traversal"],
                    "answer": "Breadth-first search",
                },
                {
                    "question": "What is the time complexity of DFS/BFS on a graph stored as an adjacency list?",
                    "options": ["O(V + E)", "O(V^2)", "O(E^2)"],
                    "answer": "O(V + E)",
                },
            ]
        },
    },
    {
        "title": "Heaps 101",
        "data_structure_type": "Heap",
        "conceptual_breakdown": (
            "## Heaps\n\n"
            "A heap is a complete binary tree stored in an array where every "
            "parent satisfies the heap property: in a max-heap, each parent is "
            "greater than or equal to its children (min-heap: less than or equal). "
            "The root always holds the max (or min) element.\n\n"
            "### Common Patterns\n\n"
            "Heaps power priority queues, the top-k elements pattern, and "
            "heapsort. Python's heapq module implements a min-heap; negate values "
            "to simulate a max-heap.\n\n"
            "### Time Complexity\n\n"
            "- Find min/max: O(1)\n- Insert: O(log n)\n- Extract min/max: O(log n)\n"
            "- Build heap from array: O(n)"
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "In a max-heap, where is the largest element located?",
                    "options": ["At the root", "At a leaf", "In the middle"],
                    "answer": "At the root",
                },
                {
                    "question": "What is the time complexity of inserting a new element into a heap?",
                    "options": ["O(log n)", "O(1)", "O(n)"],
                    "answer": "O(log n)",
                },
            ]
        },
    },
    {
        "title": "Tries 101",
        "data_structure_type": "Trie",
        "conceptual_breakdown": (
            "## Tries\n\n"
            "A trie (prefix tree) stores strings character by character along "
            "paths from the root, so that words sharing a prefix share the same "
            "path. Each node typically holds links to child nodes and a flag "
            "marking the end of a word.\n\n"
            "### Common Patterns\n\n"
            "Tries excel at prefix search, autocomplete, and spell-checking, "
            "since checking whether any word starts with a given prefix takes "
            "time proportional to the prefix length, not the number of words "
            "stored.\n\n"
            "### Time Complexity\n\n"
            "- Insert: O(L) where L is the word length\n- Search: O(L)\n"
            "- Prefix search: O(L)"
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "What do nodes that share a common prefix share in a trie?",
                    "options": [
                        "The same path from the root",
                        "The same memory address",
                        "Nothing, each word is stored separately",
                    ],
                    "answer": "The same path from the root",
                },
                {
                    "question": "What is the time complexity of searching for a word of length L in a trie?",
                    "options": ["O(L)", "O(n) where n is the number of words", "O(L^2)"],
                    "answer": "O(L)",
                },
            ]
        },
    },
    {
        "title": "Dynamic Programming 101",
        "data_structure_type": "Dynamic Programming",
        "conceptual_breakdown": (
            "## Dynamic Programming\n\n"
            "Dynamic programming (DP) solves problems by breaking them into "
            "overlapping subproblems, solving each subproblem once, and storing "
            "(memoizing) the result for reuse. It applies when a problem has "
            "optimal substructure: an optimal solution can be built from optimal "
            "solutions to subproblems.\n\n"
            "### Common Patterns\n\n"
            "Top-down DP uses recursion plus a memo cache; bottom-up DP fills a "
            "table iteratively from the smallest subproblems up. Classic examples "
            "include Fibonacci, the knapsack problem, and longest common "
            "subsequence.\n\n"
            "### Time Complexity\n\n"
            "DP typically trades space for time: a naive recursive solution "
            "that's exponential (e.g. O(2^n) for Fibonacci) becomes O(n) or "
            "O(n*m) once overlapping subproblems are cached."
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "What property must a problem have for dynamic programming to apply?",
                    "options": [
                        "Overlapping subproblems and optimal substructure",
                        "It must be solvable in O(1)",
                        "It must involve a linked list",
                    ],
                    "answer": "Overlapping subproblems and optimal substructure",
                },
                {
                    "question": "What is the main difference between top-down and bottom-up DP?",
                    "options": [
                        "Top-down uses recursion with memoization; bottom-up fills a table iteratively",
                        "Top-down is always faster",
                        "Bottom-up cannot be used with arrays",
                    ],
                    "answer": "Top-down uses recursion with memoization; bottom-up fills a table iteratively",
                },
            ]
        },
    },
    {
        "title": "Recursion 101",
        "data_structure_type": "Recursion",
        "conceptual_breakdown": (
            "## Recursion\n\n"
            "A recursive function solves a problem by calling itself on smaller "
            "inputs, until it reaches a base case that can be answered directly "
            "without further recursion. Every recursive call adds a new frame to "
            "the call stack.\n\n"
            "### Common Patterns\n\n"
            "Recursion shines on problems with a naturally recursive structure: "
            "tree traversals, divide-and-conquer (merge sort, quicksort), and "
            "backtracking. Always define the base case first to avoid infinite "
            "recursion.\n\n"
            "### Time Complexity\n\n"
            "Depends on the number of calls and work per call - a single-branch "
            "recursion over n elements is O(n), while an unmemoized branching "
            "recursion (like naive Fibonacci) can be O(2^n)."
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "What stops a recursive function from calling itself forever?",
                    "options": ["The base case", "The for loop", "The return type"],
                    "answer": "The base case",
                },
                {
                    "question": "What data structure keeps track of active recursive calls?",
                    "options": ["The call stack", "A hash table", "A queue"],
                    "answer": "The call stack",
                },
            ]
        },
    },
    {
        "title": "Sorting Algorithms 101",
        "data_structure_type": "Sorting",
        "conceptual_breakdown": (
            "## Sorting Algorithms\n\n"
            "Sorting arranges elements into a defined order. Simple algorithms "
            "like bubble sort and insertion sort run in O(n^2) but are easy to "
            "reason about; efficient algorithms like merge sort and quicksort run "
            "in O(n log n) using divide-and-conquer.\n\n"
            "### Common Patterns\n\n"
            "Merge sort guarantees O(n log n) and is stable, at the cost of O(n) "
            "extra space. Quicksort is typically faster in practice but has an "
            "O(n^2) worst case without care in pivot selection. Many problems "
            "become trivial once the input is sorted.\n\n"
            "### Time Complexity\n\n"
            "- Bubble/Insertion/Selection sort: O(n^2)\n"
            "- Merge sort: O(n log n), O(n) space\n"
            "- Quicksort: O(n log n) average, O(n^2) worst case\n"
            "- Python's built-in sort (Timsort): O(n log n)"
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "What is the average time complexity of merge sort?",
                    "options": ["O(n log n)", "O(n^2)", "O(n)"],
                    "answer": "O(n log n)",
                },
                {
                    "question": "Which sorting algorithm strategy does merge sort use?",
                    "options": ["Divide and conquer", "Greedy", "Backtracking"],
                    "answer": "Divide and conquer",
                },
            ]
        },
    },
    {
        "title": "Binary Search 101",
        "data_structure_type": "Binary Search",
        "conceptual_breakdown": (
            "## Binary Search\n\n"
            "Binary search finds a target in a sorted array by repeatedly halving "
            "the search space: compare the target to the middle element, then "
            "discard the half that can't contain it.\n\n"
            "### Common Patterns\n\n"
            "Binary search isn't limited to arrays - it applies to any monotonic "
            "search space, such as 'find the smallest value that satisfies a "
            "condition' (binary search on the answer).\n\n"
            "### Time Complexity\n\n"
            "- Search: O(log n)\n"
            "- Requires the input to be sorted (or the search space to be monotonic)"
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "What is a requirement for binary search to work correctly?",
                    "options": [
                        "The array must be sorted",
                        "The array must contain only integers",
                        "The array must have an even length",
                    ],
                    "answer": "The array must be sorted",
                },
                {
                    "question": "What is the time complexity of binary search on an array of size n?",
                    "options": ["O(log n)", "O(n)", "O(n log n)"],
                    "answer": "O(log n)",
                },
            ]
        },
    },
    {
        "title": "Two Pointers 101",
        "data_structure_type": "Two Pointers",
        "conceptual_breakdown": (
            "## Two Pointers\n\n"
            "The two-pointer technique uses two indices that move through a "
            "sequence (often from opposite ends, or one ahead of the other) to "
            "avoid nested loops. It works especially well on sorted arrays.\n\n"
            "### Common Patterns\n\n"
            "Opposite-direction pointers solve problems like 'pair sum in a "
            "sorted array' or 'reverse an array in place' in O(n). Same-direction "
            "(fast/slow) pointers detect cycles in linked lists and remove "
            "duplicates in place.\n\n"
            "### Time Complexity\n\n"
            "Two pointers typically turn an O(n^2) brute-force scan into O(n), "
            "using O(1) extra space."
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "What kind of input does the opposite-direction two-pointer technique typically require?",
                    "options": ["A sorted array", "A binary tree", "A hash table"],
                    "answer": "A sorted array",
                },
                {
                    "question": "What is the typical time complexity improvement two pointers provide over a nested-loop brute force?",
                    "options": ["From O(n^2) to O(n)", "From O(n) to O(1)", "From O(log n) to O(1)"],
                    "answer": "From O(n^2) to O(n)",
                },
            ]
        },
    },
    {
        "title": "Sliding Window 101",
        "data_structure_type": "Sliding Window",
        "conceptual_breakdown": (
            "## Sliding Window\n\n"
            "The sliding window technique maintains a subrange (window) over an "
            "array or string, expanding and shrinking its boundaries to avoid "
            "recomputing overlapping work. It's a specialization of the "
            "two-pointer technique for contiguous ranges.\n\n"
            "### Common Patterns\n\n"
            "Fixed-size windows compute things like the maximum sum of any k "
            "consecutive elements. Variable-size windows grow while a condition "
            "holds and shrink when it's violated - useful for 'longest substring "
            "without repeating characters' style problems.\n\n"
            "### Time Complexity\n\n"
            "Each element enters and leaves the window at most once, so most "
            "sliding window solutions run in O(n) even though they look like they "
            "have nested loops."
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "What does a sliding window avoid recomputing?",
                    "options": [
                        "Overlapping work between adjacent windows",
                        "The array's length",
                        "The hash of each element",
                    ],
                    "answer": "Overlapping work between adjacent windows",
                },
                {
                    "question": "What is the typical time complexity of a sliding window solution over an array of size n?",
                    "options": ["O(n)", "O(n^2)", "O(n log n)"],
                    "answer": "O(n)",
                },
            ]
        },
    },
    {
        "title": "Backtracking 101",
        "data_structure_type": "Backtracking",
        "conceptual_breakdown": (
            "## Backtracking\n\n"
            "Backtracking builds a solution incrementally, and abandons "
            "('backtracks from') a partial solution as soon as it's clear it "
            "can't be completed. It's a refinement of brute-force search that "
            "prunes invalid branches early.\n\n"
            "### Common Patterns\n\n"
            "Classic backtracking problems include permutations, combinations, "
            "N-Queens, and Sudoku solving: try a choice, recurse, and undo the "
            "choice if it doesn't lead to a valid solution.\n\n"
            "### Time Complexity\n\n"
            "Backtracking is often exponential in the worst case (e.g. O(n!) for "
            "permutations), but pruning invalid branches early makes it far "
            "faster in practice than exhaustive brute force."
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "What does backtracking do when a partial solution can't be completed?",
                    "options": [
                        "Undoes the last choice and tries another",
                        "Restarts the whole program",
                        "Ignores the constraint and continues",
                    ],
                    "answer": "Undoes the last choice and tries another",
                },
                {
                    "question": "Which classic puzzle is commonly solved with backtracking?",
                    "options": ["N-Queens", "Binary search", "Hash table lookup"],
                    "answer": "N-Queens",
                },
            ]
        },
    },
    {
        "title": "Greedy Algorithms 101",
        "data_structure_type": "Greedy",
        "conceptual_breakdown": (
            "## Greedy Algorithms\n\n"
            "A greedy algorithm makes the locally optimal choice at each step, "
            "hoping it leads to a globally optimal solution. Greedy only works "
            "when a problem has the 'greedy choice property' - Huffman coding "
            "and activity selection are classic examples where it provably "
            "produces an optimal result.\n\n"
            "### Common Patterns\n\n"
            "Sorting the input first is a common first step in greedy algorithms "
            "(e.g. sort intervals by end time for activity selection). Always "
            "verify the greedy choice property holds - greedy doesn't work for "
            "every optimization problem (e.g. it fails for the general knapsack "
            "problem).\n\n"
            "### Time Complexity\n\n"
            "Greedy algorithms are often O(n log n), dominated by an initial "
            "sort, with O(n) additional work to scan through the sorted input once."
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "What does a greedy algorithm do at each step?",
                    "options": [
                        "Makes the locally optimal choice",
                        "Tries every possible option",
                        "Waits until the end to decide",
                    ],
                    "answer": "Makes the locally optimal choice",
                },
                {
                    "question": "Which classic algorithm uses a greedy approach to build an optimal prefix code?",
                    "options": ["Huffman coding", "Binary search", "Merge sort"],
                    "answer": "Huffman coding",
                },
            ]
        },
    },
    {
        "title": "Bit Manipulation 101",
        "data_structure_type": "Bit Manipulation",
        "conceptual_breakdown": (
            "## Bit Manipulation\n\n"
            "Bit manipulation uses bitwise operators (AND &, OR |, XOR ^, NOT ~, "
            "shifts << >>) to work directly with the binary representation of "
            "numbers, often replacing arithmetic or loops with a single "
            "constant-time operation.\n\n"
            "### Common Patterns\n\n"
            "XOR cancels out pairs of equal values, which is handy for 'find the "
            "single non-duplicate number.' Shifting left by k multiplies by 2^k; "
            "shifting right divides by 2^k. Checking n & (n - 1) == 0 tests "
            "whether n is a power of two.\n\n"
            "### Time Complexity\n\n"
            "Bitwise operations run in O(1) per operation, since they map "
            "directly to hardware instructions operating on fixed-width integers."
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "What does XOR-ing a number with itself produce?",
                    "options": ["0", "The number itself", "1"],
                    "answer": "0",
                },
                {
                    "question": "What is the time complexity of a single bitwise operation like AND or XOR?",
                    "options": ["O(1)", "O(n)", "O(log n)"],
                    "answer": "O(1)",
                },
            ]
        },
    },
    {
        "title": "Union-Find 101",
        "data_structure_type": "Union-Find",
        "conceptual_breakdown": (
            "## Union-Find (Disjoint Set)\n\n"
            "A union-find (disjoint set union) structure tracks a collection of "
            "elements split into non-overlapping groups. It supports two "
            "operations: find (which group does an element belong to?) and union "
            "(merge two groups).\n\n"
            "### Common Patterns\n\n"
            "Union-find is the standard tool for detecting cycles in an "
            "undirected graph and for Kruskal's minimum spanning tree algorithm. "
            "Path compression (flattening the tree during find) and union by "
            "rank/size keep operations nearly constant time.\n\n"
            "### Time Complexity\n\n"
            "With path compression and union by rank, both find and union run in "
            "amortized O(alpha(n)) time, where alpha is the inverse Ackermann "
            "function - effectively constant for any practical input size."
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "What two operations does a union-find structure support?",
                    "options": ["find and union", "push and pop", "insert and delete"],
                    "answer": "find and union",
                },
                {
                    "question": "What technique flattens the tree during a find operation to speed up future calls?",
                    "options": ["Path compression", "Binary search", "Memoization"],
                    "answer": "Path compression",
                },
            ]
        },
    },
    {
        "title": "Sets 101",
        "data_structure_type": "Set",
        "conceptual_breakdown": (
            "## Sets\n\n"
            "A set is an unordered collection of unique elements, typically "
            "backed by a hash table for O(1) average membership tests. Sets "
            "support mathematical operations like union, intersection, and "
            "difference.\n\n"
            "### Common Patterns\n\n"
            "Use a set whenever you need fast 'have I seen this before?' checks "
            "or need to deduplicate a collection - it turns many O(n^2) pairwise "
            "comparisons into O(n).\n\n"
            "### Time Complexity\n\n"
            "- Add: O(1) average\n- Membership test: O(1) average\n"
            "- Union of two sets: O(len(a) + len(b))\n"
            "- Intersection: O(min(len(a), len(b)))"
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "What is the defining property of a set?",
                    "options": [
                        "It contains only unique elements",
                        "It preserves insertion order",
                        "It only stores numbers",
                    ],
                    "answer": "It contains only unique elements",
                },
                {
                    "question": "What is the average time complexity of a membership test (x in s) on a set?",
                    "options": ["O(1)", "O(n)", "O(log n)"],
                    "answer": "O(1)",
                },
            ]
        },
    },
    {
        "title": "Matrices 101",
        "data_structure_type": "Matrix",
        "conceptual_breakdown": (
            "## Matrices (2D Arrays)\n\n"
            "A matrix is a 2D array: a grid of elements accessed by a row and "
            "column index. In most languages it's represented as an array of "
            "arrays (rows), giving O(1) access to any cell by (row, col).\n\n"
            "### Common Patterns\n\n"
            "Matrix problems often involve traversal patterns - row-by-row, "
            "column-by-column, diagonally, or spiraling inward - and in-place "
            "transformations like rotating a matrix 90 degrees or transposing it "
            "(swapping rows and columns).\n\n"
            "### Time Complexity\n\n"
            "- Access a cell: O(1)\n- Traverse every cell: O(rows * cols)\n"
            "- Transpose in place: O(rows * cols)"
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "What is the time complexity of accessing a single cell in a matrix by (row, col)?",
                    "options": ["O(1)", "O(rows + cols)", "O(rows * cols)"],
                    "answer": "O(1)",
                },
                {
                    "question": "What does transposing a matrix do?",
                    "options": ["Swaps rows and columns", "Sorts every row", "Deletes the diagonal"],
                    "answer": "Swaps rows and columns",
                },
            ]
        },
    },
    {
        "title": "Strings 101",
        "data_structure_type": "String",
        "conceptual_breakdown": (
            "## Strings\n\n"
            "A string is a sequence of characters. In Python, strings are "
            "immutable, so operations like concatenation in a loop create a new "
            "string each time - use a list and ''.join() to build strings "
            "efficiently.\n\n"
            "### Common Patterns\n\n"
            "Many string problems reuse array techniques (two pointers, sliding "
            "window) since a string is just a character array. Frequency "
            "counting with a hash table or fixed-size array solves anagram and "
            "character-count problems in O(n).\n\n"
            "### Time Complexity\n\n"
            "- Access a character by index: O(1)\n"
            "- Concatenation of two strings of length n and m: O(n + m)\n"
            "- Building a string with repeated concatenation in a loop: O(n^2) "
            "unless you use ''.join()"
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "Why is repeatedly concatenating strings with + in a loop inefficient in Python?",
                    "options": [
                        "Strings are immutable, so each + creates a new string",
                        "Python strings are stored as linked lists",
                        "The + operator is deprecated",
                    ],
                    "answer": "Strings are immutable, so each + creates a new string",
                },
                {
                    "question": "What is the time complexity of accessing a character at a given index in a string?",
                    "options": ["O(1)", "O(n)", "O(log n)"],
                    "answer": "O(1)",
                },
            ]
        },
    },
    {
        "title": "Big-O / Complexity Analysis 101",
        "data_structure_type": "Big-O",
        "conceptual_breakdown": (
            "## Big-O / Complexity Analysis\n\n"
            "Big-O notation describes how an algorithm's running time (or memory "
            "use) grows as the input size n grows, ignoring constant factors and "
            "lower-order terms. It answers 'how does this scale?' rather than "
            "'how fast is this today?'\n\n"
            "### Common Complexities (fastest to slowest)\n\n"
            "O(1) constant, O(log n) logarithmic, O(n) linear, O(n log n) "
            "linearithmic, O(n^2) quadratic, O(2^n) exponential, O(n!) factorial.\n\n"
            "### Why It Matters\n\n"
            "An O(n^2) solution that's fine for n=100 can take hours for "
            "n=1,000,000, while an O(n log n) solution stays fast. Always "
            "consider the worst case - Big-O describes growth rate, not a "
            "guarantee of raw speed for small inputs."
        ),
        "interactive_quiz_data": {
            "questions": [
                {
                    "question": "What does Big-O notation describe?",
                    "options": [
                        "How an algorithm's cost grows as input size increases",
                        "The exact number of seconds an algorithm takes",
                        "The programming language used",
                    ],
                    "answer": "How an algorithm's cost grows as input size increases",
                },
                {
                    "question": "Which of these grows the fastest as n increases?",
                    "options": ["O(2^n)", "O(n log n)", "O(log n)"],
                    "answer": "O(2^n)",
                },
            ]
        },
    },
]


def seed_initial_data(db: Session) -> None:
    for problem_data in PROBLEMS:
        existing = db.query(Problem).filter(Problem.slug == problem_data["slug"]).first()
        if existing is None:
            db.add(Problem(**problem_data))
        else:
            for key, value in problem_data.items():
                setattr(existing, key, value)

    for module_data in STUDY_MODULES:
        existing = db.query(StudyModule).filter(StudyModule.title == module_data["title"]).first()
        if existing is None:
            db.add(StudyModule(**module_data))
        else:
            for key, value in module_data.items():
                setattr(existing, key, value)

    db.commit()
