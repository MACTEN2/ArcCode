// Reference diagrams from Wikimedia Commons (public domain / CC-licensed),
// hotlinked rather than bundled locally.

const ARRAY = {
  src: "https://upload.wikimedia.org/wikipedia/commons/4/4c/1_dimensional_float_array_in_C.svg",
  alt: "Diagram of a one-dimensional array with indexed elements",
  credit: "Wikimedia Commons",
};
const LINKED_LIST = {
  src: "https://upload.wikimedia.org/wikipedia/commons/f/f5/Node_chain.svg",
  alt: "Diagram of singly linked nodes chained together with next pointers",
  credit: "Wikimedia Commons",
};
const TREE = {
  src: "https://upload.wikimedia.org/wikipedia/commons/d/da/Binary_search_tree.svg",
  alt: "Diagram of a binary search tree with root, branch, and leaf nodes",
  credit: "Wikimedia Commons",
};

// Keyed by StudyModule.data_structure_type
export const CONCEPT_DIAGRAMS_BY_TYPE = {
  Array: ARRAY,
  "Linked List": LINKED_LIST,
  Tree: TREE,
  Stack: {
    src: "https://upload.wikimedia.org/wikipedia/commons/e/e4/Lifo_stack.svg",
    alt: "Diagram of push and pop operations on a LIFO stack",
    credit: "Wikimedia Commons",
  },
  Queue: {
    src: "https://upload.wikimedia.org/wikipedia/commons/5/52/Data_Queue.svg",
    alt: "Diagram of enqueue and dequeue operations on a FIFO queue",
    credit: "Wikimedia Commons",
  },
  "Hash Table": {
    src: "https://upload.wikimedia.org/wikipedia/commons/5/58/Hash_table_4_1_1_0_0_1_0_LL.svg",
    alt: "Diagram of keys mapped through a hash function into a hash table",
    credit: "Wikimedia Commons",
  },
  Graph: {
    src: "https://upload.wikimedia.org/wikipedia/commons/d/d9/Example_of_simple_undirected_graph_3.svg",
    alt: "Diagram of a simple undirected graph with numbered vertices and edges",
    credit: "Wikimedia Commons",
  },
  Heap: {
    src: "https://upload.wikimedia.org/wikipedia/commons/3/38/Max-Heap.svg",
    alt: "Diagram of a max-heap binary tree",
    credit: "Wikimedia Commons",
  },
  Trie: {
    src: "https://upload.wikimedia.org/wikipedia/commons/c/c0/Trie_representation.png",
    alt: "Diagram of a trie storing strings by shared character prefixes",
    credit: "Wikimedia Commons",
  },
  Recursion: {
    src: "https://upload.wikimedia.org/wikipedia/commons/1/17/CPT-Recursion-Factorial-Code.svg",
    alt: "Diagram of the recursive call stack for computing a factorial",
    credit: "Wikimedia Commons",
  },
  Sorting: {
    src: "https://upload.wikimedia.org/wikipedia/commons/8/83/Bubblesort-edited-color.svg",
    alt: "Visualization of elements swapping into sorted order",
    credit: "Wikimedia Commons",
  },
  "Binary Search": {
    src: "https://upload.wikimedia.org/wikipedia/commons/0/06/Binary_search.svg",
    alt: "Diagram of binary search narrowing in on a target value in a sorted array",
    credit: "Wikimedia Commons",
  },
  Backtracking: {
    src: "https://upload.wikimedia.org/wikipedia/commons/6/69/Solution_A_for_8_Queen_Puzzles.png",
    alt: "A solved 8-Queens board, a classic backtracking example",
    credit: "Wikimedia Commons",
  },
  Greedy: {
    src: "https://upload.wikimedia.org/wikipedia/commons/9/90/Huffman_tree_1.svg",
    alt: "Diagram of a Huffman coding tree built greedily from character frequencies",
    credit: "Wikimedia Commons",
  },
  "Union-Find": {
    src: "https://upload.wikimedia.org/wikipedia/commons/a/ac/Dsu_disjoint_sets_final.svg",
    alt: "Diagram of elements grouped into disjoint sets",
    credit: "Wikimedia Commons",
  },
  Set: {
    src: "https://upload.wikimedia.org/wikipedia/commons/3/30/Venn0111.svg",
    alt: "Venn diagram showing the union of two overlapping sets",
    credit: "Wikimedia Commons",
  },
  "Big-O": {
    src: "https://upload.wikimedia.org/wikipedia/commons/7/7e/Comparison_computational_complexity.svg",
    alt: "Chart comparing the growth rates of common Big-O complexity classes",
    credit: "Wikimedia Commons",
  },
};

// Keyed by Problem.category, reusing the same base diagrams shown in the Study Center
export const CONCEPT_DIAGRAMS_BY_CATEGORY = {
  Arrays: ARRAY,
  "Linked Lists": LINKED_LIST,
  Trees: TREE,
};
