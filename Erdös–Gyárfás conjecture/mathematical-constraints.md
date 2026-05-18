Mathematical Constraints: The Erdős-Gyárfás Conjecture
======================================================

Do not waste compute searching graph topologies where the conjecture is mathematically proven to be true. You must intentionally design your Python generators to avoid these structures.

Proven Bounds & Exclusions:
---------------------------

1.  **Planar Graphs:** The conjecture has been proven true for 3-connected cubic planar graphs.
    
    *   **AI Action:** DO NOT generate planar graphs. Focus your networkx generation on high-genus, non-planar, highly twisted topologies.
        
2.  **Claw-Free Cubic Graphs:** A "claw" is a $K\_{1,3}$ induced subgraph. Research has proven that any cubic claw-free counterexample must have at least 114 vertices.
    
    *   **AI Action:** If you are fuzzing small graphs (nodes $N=10$ to $N=50$), your generator MUST intentionally inject "claws" ($K\_{1,3}$ subgraphs). If you generate claw-free graphs, $N$ must be $\\ge 114$.
        
3.  $P\_{13}$**\-Free Graphs:** Recent literature suggests bounds around graphs without long induced paths.
    
    *   **AI Action:** Ensure your generated counterexamples have long induced paths. Avoid graphs with extremely small diameters relative to their vertex count.
        
4.  **Bipartite Graphs:** While not completely solved for all bipartite graphs, highly symmetrical bipartite cubic graphs often contain 4-cycles trivially.
    
    *   **AI Action:** If testing bipartite graphs, ensure your generator strictly enforces a girth of at least 5 (no triangles, no 4-cycles) before beginning the heavy power-of-2 cycle search.
        

Optimization Advice for AI:
---------------------------

*   **Girth:** A 4-cycle is a power of 2. Therefore, your counterexample MUST have a girth $\\ge 5$. Program your scripts to immediately reject any graph with a 4-cycle before doing deeper cycle analysis.
    
*   **Early Stopping:** Do not use nx.simple\_cycles() to find all cycles. It is $O(2^V)$ and will crash the computer. Write a custom DFS/BFS that returns False the exact moment it hits a path length of 4, 8, 16, or 32 that connects back to the start.