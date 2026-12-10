# Disaster Resource Allocation System (DRAS)
**Fundamental Data Structures and Algorithms Project in Python**

---

## 📌 1. Project Overview
The **Disaster Resource Allocation System (DRAS)** is a pure Data Structures and Algorithms (DSA) project engineered exclusively for **Emergency Resource Allocation & Logistics Management**.

The system manages dynamic commodity inventories, coordinates inbound emergency resource request dispatch lines, maintains action audit logs with undo capabilities, evaluates mathematical supply demand formulas, enforces hierarchical logistics authority, organizes high-speed resource catalogs in Binary Search Trees, and calculates optimal distribution routes across emergency transport networks.

This project is built **strictly using fundamental Data Structures and Algorithms** without third-party frameworks or libraries.

---

## 🎯 2. Course Learning Outcomes (CLO) & Syllabus Mapping

### **Phase 1: Core Data Handling using Linear Structures (CLO1)**
| Syllabus Requirement | DSA Implementation | Resource Allocation Context | File / Class |
|---|---|---|---|
| **1. Dataset Input** | Records / Dictionaries | Emergency resource batches (Resource ID, Name, Category, Stock Quantities, Urgency) | `SAMPLE_RESOURCE_DATASET` |
| **2. Linked List Data Storage** | Singly Linked List (`insert_beginning`, `insert_end`, `delete_by_id`, `search`, `display`) | Dynamic resource inventory tracking available and allocated commodity stocks | `ResourceManifestLinkedList` |
| **3. Stack & Queue** | Custom LIFO Stack & FIFO Queue | • **Queue**: FIFO Inbound pipeline of pending requests requesting resources<br>• **Stack**: Allocation audit history log with instant **Undo** capability | `Queue`, `Stack` |
| **4. Expression Handling** | Infix to Postfix conversion & Postfix Evaluation using Stack | Evaluates dynamic emergency resource formulas:<br>• **Formula 1 (Demand Ratio)**: `( R / A ) * 100`<br>• **Formula 2 (Urgency Priority Score)**: `( U * 20 ) + ( ( R / A ) * 50 )` | `ResourceFormulaEvaluator` |
| **5. Algorithm Efficiency** | Iterative vs. Recursive list summation | Comparing step count, time complexity, and call-stack space overhead for summing total resource stock | `EfficiencyBenchmark` |

---

### **Phase 2: Structured Data Representation (CLO2)**
| Syllabus Requirement | DSA Implementation | Resource Allocation Context | File / Class |
|---|---|---|---|
| **1. Binary Tree** | Binary Tree with Left & Right child pointers | Resource Allocation Authority hierarchy (Global Director $\rightarrow$ Regional Hubs $\rightarrow$ Field Depots) | `ResourceAllocationTree` |
| **2. Tree Traversals** | Preorder, Inorder, and Postorder Traversals | • **Preorder**: Top-down allocation quotas and policy directives<br>• **Inorder**: Cross-sector stock auditing and inventory balancing<br>• **Postorder**: Bottom-up resource readiness clearance and replenishment requests | `preorder_traversal`, `inorder_traversal`, `postorder_traversal` |
| **3. Binary Search Tree (BST)** | BST with `insert`, `search`, and sorted in-order traversal | Rapid search ($O(\log n)$) for emergency commodities and storage bays indexed by numeric Resource ID | `ResourceCatalogBST`, `ResourceBSTNode` |
| **4. Graph Representation** | Adjacency List (dictionary of lists) | Supply chain logistics and transport road network connecting central warehouses to regional depots and field allocation centers | `ResourceDistributionGraph` |
| **5. Graph Traversals** | Breadth-First Search (BFS) & Depth-First Search (DFS) | • **BFS**: Level-by-level resource dispatch reaching closest distribution hubs first (Tier 1 $\rightarrow$ Tier 2 $\rightarrow$ Tier 3)<br>• **DFS**: Deep pipeline route reconnaissance verifying connectivity to remote allocation outposts | `bfs()`, `dfs()` |

---

### **Phase 3: Data Processing using Searching and Sorting (CLO3)**
| Syllabus Requirement | DSA Implementation | Resource Allocation Context | File / Class |
|---|---|---|---|
| **1. Searching Algorithms** | Linear Search & Binary Search with comparison metrics | • **Linear Search**: Sequential scan across unsorted field batches to locate supplies by name, bay, or category ($O(n)$)<br>• **Binary Search**: Divide-and-conquer logarithmic lookup ($O(\log n)$) on sorted catalog to pinpoint critical supplies by ID or stock levels | `LinearSearchEngine`, `BinarySearchEngine`, `SearchAndSortBenchmark` |
| **2. Sorting Techniques** | Merge Sort, Quick Sort & Insertion Sort | • **Merge Sort**: Stable $O(n \log n)$ divide-and-conquer sorting to order inventory by available stock (ascending) to identify shortages<br>• **Quick Sort**: In-place $O(n \log n)$ partitioning to order resources by emergency urgency score (descending)<br>• **Insertion Sort**: Adaptive $O(n^2)$ incremental sorting for newly arriving relief consignments | `MergeSort`, `QuickSort`, `InsertionSort` |
| **3. Data Analysis Workflow** | End-to-end analytical pipeline (Ingest $\rightarrow$ Scan $\rightarrow$ Multi-Key Sort $\rightarrow$ Binary Search $\rightarrow$ Directive Report) | Ingests crisis inventory, filters vulnerable batches below safety reserve threshold ($< 300$), sorts with composite urgency key, and produces actionable logistics dispatch directives | `DisasterDataAnalysisWorkflow` |
| **4. Heap & Priority Processing** | Binary Min-Heap & Max-Heap from scratch using array formulas | • **Min-Heap**: Surfaces commodities with the lowest available stock for urgent depot replenishment ($O(1)$ peek, $O(\log n)$ extraction)<br>• **Max-Heap**: Prioritizes emergency requests by dynamic severity score, ensuring life-threatening cases are dispatched ahead of routine requisitions | `ResourceMinHeap`, `EmergencyRequestMaxHeap` |

---

### **Phase 4: Basic Algorithmic Problem Solving for Data Optimization (CLO2)**
| Syllabus Requirement | DSA Implementation | Resource Allocation Context | File / Class |
|---|---|---|---|
| **1. Applying Greedy Approach** | Algorithmic Problem Modeling & Mathematical Formulation | • **Greedy**: Continuous cargo airlift optimization ($V/W$ utility density) and emergency airlift corridor activity selection | `GreedyCargoOptimizer`, `GreedyMissionScheduler` |
| **2. Solving Optimization Paradigms** | Greedy choice proof & optimal substructure | • **Greedy Proof**: Proves optimal substructure and greedy choice for fractional emergency relief cargo | `optimize_cargo_load()`, `schedule_missions()` |
| **3. Implementing Algorithms** | Pure Python algorithmic engines without external libraries | Full implementation of Fractional Knapsack and Greedy Activity Selection | `phase4_optimization.py` |
| **4. Complete Workflow Testing** | End-to-end automated validation suite | Validates payload limits, utility density sorting, and non-conflicting mission scheduling | `run_phase4_demo()` |

---

## ⏱️ 3. Computational Complexity Analysis

| Data Structure / Algorithm | Operation | Time Complexity (Average) | Time Complexity (Worst) | Space Complexity |
|---|---|---|---|---|
| **Singly Linked List** | Insert at Head (Urgent Stock) | $O(1)$ | $O(1)$ | $O(1)$ |
| **Singly Linked List** | Insert at Tail (Standard Stock) | $O(n)$ | $O(n)$ | $O(1)$ |
| **Singly Linked List** | Search / Delete by Resource ID | $O(n)$ | $O(n)$ | $O(1)$ |
| **FIFO Queue** | Enqueue (New Request) / Dequeue (Allocate) | $O(1)$ / $O(n)$ | $O(1)$ / $O(n)$ | $O(n)$ total elements |
| **LIFO Stack** | Push (Log) / Pop (Undo) / Peek | $O(1)$ | $O(1)$ | $O(n)$ total elements |
| **Infix to Postfix** | Shunting-Yard Algorithm | $O(N)$ | $O(N)$ | $O(N)$ stack space |
| **Iterative Stock Sum** | Linked List traversal | $O(n)$ | $O(n)$ | $O(1)$ auxiliary |
| **Recursive Stock Sum** | Linked List traversal | $O(n)$ | $O(n)$ | $O(n)$ call stack |
| **Binary Search Tree** | Search / Insert by Resource ID | $O(\log n)$ | $O(n)$ | $O(n)$ total nodes |
| **Binary Tree Traversals** | Pre / In / Post-Order | $O(V)$ | $O(V)$ | $O(h)$ where $h$ is height |
| **Graph (Adjacency List)** | BFS / DFS | $O(V + E)$ | $O(V + E)$ | $O(V)$ visited set & queue |
| **Linear Search** | Unsorted resource scanning | $O(n)$ | $O(n)$ | $O(1)$ auxiliary |
| **Binary Search** | Divide-and-conquer on sorted key | $O(\log n)$ | $O(\log n)$ | $O(1)$ iterative |
| **Merge Sort** | Stable divide-and-conquer sort | $O(n \log n)$ | $O(n \log n)$ | $O(n)$ merge buffer |
| **Quick Sort** | In-place partitioning sort | $O(n \log n)$ | $O(n^2)$ | $O(\log n)$ recursion |
| **Insertion Sort** | Incremental batch sorting | $O(n^2)$ | $O(n^2)$ | $O(1)$ in-place |
| **Binary Min/Max-Heap** | Peek Priority Element | $O(1)$ | $O(1)$ | $O(1)$ |
| **Binary Min/Max-Heap** | Insert / Extract Priority Item | $O(\log n)$ | $O(\log n)$ | $O(n)$ array representation |
| **Greedy Fractional Knapsack** | Cargo Payload Optimization | $O(n \log n)$ | $O(n \log n)$ | $O(1)$ auxiliary |
| **Greedy Activity Selection** | Airlift Mission Scheduling | $O(m \log m)$ | $O(m \log m)$ | $O(1)$ auxiliary |

---

## 📂 4. Project Directory Structure
```
dsa project/
│
├── phase1_linear.py              # Phase 1: Resource Linked List, FIFO Request Queue, LIFO Audit Stack, Formula Evaluator, Efficiency
├── phase2_structured.py          # Phase 2: Authority Binary Tree, Traversals, Resource Catalog BST, Logistics Graph BFS/DFS
├── phase3_sorting_searching.py   # Phase 3: Linear/Binary Search, Merge/Quick/Insertion Sort, Analysis Pipeline, Priority Heaps
├── phase4_optimization.py        # Phase 4: Greedy Cargo/Missions (Fractional Knapsack & Activity Selection)
├── main.py                       # Central interactive CLI application with automated demo runner
├── server.py                     # Zero-dependency local server to launch interactive visual web dashboard
├── index.html                    # High-fidelity visual dashboard & interactive DSA visualizer
├── app.js                        # Algorithmic state engine & visual simulations in JavaScript
├── style.css                     # Cyber-clean dark theme with glassmorphism & responsive layout
└── README.md                     # Project documentation and theoretical guide
```

---

## 🚀 5. How to Run the Project

### 1. Running the Interactive CLI Terminal Application:
Open your terminal in this folder and run:
```bash
python main.py
```
This launches the full menu where you can test each data structure interactively or run automated test suites.

### 2. Running the Interactive Visual Web Dashboard:
```bash
python server.py
```
This spins up a lightweight local server and opens the browser with the visual interactive DSA command center.

### 3. Running Phase 1 Directly:
```bash
python phase1_linear.py
```

### 4. Running Phase 2 Directly:
```bash
python phase2_structured.py
```

### 5. Running Phase 3 Directly:
```bash
python phase3_sorting_searching.py
```

### 6. Running Phase 4 Directly:
```bash
python phase4_optimization.py
```

---

## 💡 6. Viva & Presentation Highlights

1. **Why use a Singly Linked List for Resource Inventory?**
   - Resource batches and emergency shipments arrive dynamically during crises. A Linked List allows $O(1)$ head insertion for urgent shipments without requiring contiguous pre-allocated memory or costly array resizes.

2. **Why use a FIFO Queue for Resource Requests?**
   - Fair and systematic allocation requires First-Come, First-Served (FIFO) ordering. Outposts, field clinics, and community centers submitting emergency requests wait in line so that the oldest urgent request is fulfilled first.

3. **Why use a LIFO Stack for Allocation History & Undo?**
   - Last-In-First-Out (LIFO) ensures that the most recent allocation or dispatch action can be immediately rolled back or undone ($O(1)$) if an operational mistake occurs, returning reserved units back to available inventory.

4. **Why use a BST for Resource Catalog Lookups?**
   - Instead of scanning linearly through thousands of stock items ($O(n)$), a balanced BST allows finding a resource commodity by ID in $O(\log n)$ comparisons by discarding half the search space at each branch. In-order traversal naturally yields the entire catalog sorted by ID.

5. **BFS vs. DFS in Resource Distribution:**
   - **BFS** guarantees level-by-level dispatch, ensuring Tier 1 (closest hubs) receive critical supplies before Tier 2 and Tier 3 outposts.
   - **DFS** traverses deep supply branches to verify pipeline reachability and road connectivity to the most distant or isolated delivery center.

6. **Linear Search vs. Binary Search on Disaster Inventory:**
   - **Linear Search ($O(n)$)** is necessary when scanning unsorted records by arbitrary fields like commodity name or warehouse bay.
   - **Binary Search ($O(\log n)$)** requires a pre-sorted dataset (e.g., sorted by Resource ID or stock units) and drastically reduces lookup comparisons from $N$ to $\log_2 N$ (e.g., only 3-4 comparisons for 8-16 items; ~10 comparisons for 1,000 items).

7. **Merge Sort vs. Quick Sort for Emergency Resource Data:**
   - **Merge Sort** is guaranteed $O(n \log n)$ time in all cases and is **stable**, preserving the relative arrival sequence of commodities with identical stock levels.
   - **Quick Sort** operates in-place with average $O(n \log n)$ time and minimal auxiliary stack overhead, ideal for rapidly sorting priority tiers in cache memory.

8. **Why use a Min-Heap for Resource Replenishment and a Max-Heap for Emergency Dispatch?**
   - **Min-Heap**: Keeps the commodity with the lowest remaining available stock at the root ($O(1)$ peek) so replenishment procurement can immediately resupply the most depleted resource ($O(\log n)$ extraction).
   - **Max-Heap**: Dynamic emergency requests are queued by severity score so that life-threatening requisitions (e.g. oxygen, trauma kits) jump ahead of routine requests, eliminating FIFO starvation in critical disasters.

9. **Why does the Greedy Approach work for Fractional Knapsack but fail for 0/1 Knapsack?**
   - Fractional Knapsack possesses the **Greedy Choice Property**: picking the item with the highest value-to-weight ratio ($\frac{v_i}{w_i}$) never causes wasted capacity because the remaining capacity can be filled with a fraction of the next item.
   - For discrete 0/1 Knapsack, picking a high-density item can leave unusable "slack" capacity that cannot be filled by remaining large discrete items, resulting in lower total utility. Hence, 0/1 Knapsack requires **Dynamic Programming** to evaluate all combinations of overlapping subproblems.

10. **What is the state recurrence relation in Dynamic Programming 0/1 Knapsack?**
    - $DP[i][w] = DP[i-1][w]$ if $w_i > w$.
    - $DP[i][w] = \max(DP[i-1][w], v_i + DP[i-1][w - w_i])$ if $w_i \le w$.
    - At each step $i$, we choose the maximum between **excluding** item $i$ ($DP[i-1][w]$) or **including** item $i$ ($v_i + DP[i-1][w - w_i]$).

11. **How does Backtracking with Branch-and-Bound prune state-space exploration?**
    - Instead of naively searching all $2^n$ subsets, two bounding functions prune non-viable branches:
      1. **Overfill Pruning**: If $current\_sum + item > target$, prune the branch immediately.
      2. **Suffix Deficit Pruning**: If $current\_sum + remaining\_available\_sum < target$, it is mathematically impossible to reach the target even if all remaining pallets are taken; hence prune immediately.

