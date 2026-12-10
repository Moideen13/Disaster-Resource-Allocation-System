"""
================================================================================
DISASTER RESOURCE ALLOCATION SYSTEM (DRAS)
MAIN APPLICATION CONTROLLER & INTERACTIVE CLI
================================================================================
Integrates:
- Phase 1: Core Data Handling using Linear Structures (CLO1)z
- Phase 2: Structured Data Representation (CLO2)
Focused Purely on Resource Allocation Management
================================================================================
"""

import sys
from phase1_linear import (
    ResourceManifestLinkedList,
    Stack,
    Queue,
    ResourceRequest,
    AllocationAction,
    ResourceFormulaEvaluator,
    EfficiencyBenchmark,
    SAMPLE_RESOURCE_DATASET,
    run_phase1_demo
)
from phase2_structured import (
    ResourceAllocationTree,
    ResourceCatalogBST,
    ResourceDistributionGraph,
    run_phase2_demo
)
from phase3_sorting_searching import (
    LinearSearchEngine,
    BinarySearchEngine,
    MergeSort,
    QuickSort,
    InsertionSort,
    DisasterDataAnalysisWorkflow,
    ResourceMinHeap,
    EmergencyRequestMaxHeap,
    SearchAndSortBenchmark,
    SAMPLE_DISASTER_RESOURCES,
    run_phase3_demo
)
from phase4_optimization import (
    GreedyCargoOptimizer,
    GreedyMissionScheduler,
    DRAS_CORE_COMMODITIES,
    LOGISTICS_GRAPH_MISSIONS,
    run_phase4_demo
)



def print_header(title):
    print("\n" + "=" * 78)
    print(f" {title.center(76)} ")
    print("=" * 78)


class ResourceAllocationSystemApp:
    """Central Controller for the Disaster Resource Allocation System."""

    def __init__(self):
        # Phase 1 Data Structures
        self.manifest = ResourceManifestLinkedList()
        self.request_queue = Queue()
        self.action_stack = Stack()
        self._init_phase1_data()

        # Phase 2 Data Structures
        self.authority_tree = ResourceAllocationTree()
        self.authority_tree.build_sample_hierarchy()

        self.catalog_bst = ResourceCatalogBST()
        self._init_phase2_bst()

        self.route_graph = ResourceDistributionGraph()
        self._init_phase2_graph()

        # Phase 3 Data Structures
        self.min_heap = ResourceMinHeap()
        self.max_heap = EmergencyRequestMaxHeap()
        self._init_phase3_data()

    def _init_phase3_data(self):
        """Populates Phase 3 Replenishment Min-Heap and Request Priority Max-Heap strictly from real live data."""
        self.min_heap = ResourceMinHeap()
        self.max_heap = EmergencyRequestMaxHeap()
        for record in self.manifest.to_list():
            self.min_heap.insert(record.copy())

        # Max-Heap strictly populated from requests queued and moved to stack
        for req in self.request_queue.get_items():
            self.max_heap.insert({
                "request_id": req.request_id,
                "name": getattr(req, "resource_name", req.resource_id),
                "quantity": req.quantity,
                "destination": req.destination,
                "urgency": req.urgency
            })
        for act in self.action_stack.get_items():
            self.max_heap.insert({
                "request_id": getattr(act, "request_id", getattr(act, "action_id", "ACT-001")),
                "name": act.resource_name,
                "quantity": act.quantity,
                "destination": act.destination,
                "urgency": getattr(act, "urgency", "High")
            })

    def _init_phase1_data(self):
        """Populates initial linear resource dataset and structured queue/stack pipelines."""
        for record in SAMPLE_RESOURCE_DATASET:
            self.manifest.insert_at_end(record.copy())

        # Structured requests linked to actual inventory resources & destination centers
        self.request_queue.enqueue(ResourceRequest(
            "REQ-101", "RES-103", 40, "Allocation Center Alpha", "Maj. Arun", "High"
        ))
        self.request_queue.enqueue(ResourceRequest(
            "REQ-102", "RES-101", 100, "Allocation Center Beta", "Capt. Neha", "Critical"
        ))
        self.request_queue.enqueue(ResourceRequest(
            "REQ-103", "RES-102", 150, "Allocation Center Gamma", "Capt. Vikram", "High"
        ))

        # Structured allocation history logs supporting live stock undo
        self.action_stack.push(AllocationAction(
            "ACT-101", "REQ-100A", "RES-103", "First Aid Medical Kits", 40,
            "Allocation Center Alpha", ["Central Warehouse", "North Sector Depot", "Allocation Center Alpha"],
            23, "Maj. Arun", 295
        ))
        self.action_stack.push(AllocationAction(
            "ACT-102", "REQ-100B", "RES-101", "Clean Potable Water", 100,
            "Allocation Center Beta", ["Central Warehouse", "North Sector Depot", "Allocation Center Beta"],
            27, "Capt. Neha", 520
        ))

    def _init_phase2_bst(self):
        """CRITICAL LINK: Populates and synchronizes BST Catalog directly from the Linked List manifest."""
        self.catalog_bst.sync_from_linked_list(self.manifest)

    def _init_phase2_graph(self):
        """Populates supply route logistics distribution graph."""
        self.route_graph.add_route("Central Warehouse", "North Sector Depot", 15)
        self.route_graph.add_route("Central Warehouse", "South Sector Depot", 20)
        self.route_graph.add_route("North Sector Depot", "Allocation Center Alpha", 8)
        self.route_graph.add_route("North Sector Depot", "Allocation Center Beta", 12)
        self.route_graph.add_route("South Sector Depot", "Allocation Center Gamma", 14)
        self.route_graph.add_route("South Sector Depot", "Allocation Center Delta", 18)
        self.route_graph.add_route("Allocation Center Beta", "Air Freight Logistics Base", 6)
        self.route_graph.add_route("Allocation Center Delta", "Air Freight Logistics Base", 10)

    # ==========================================================================
    # INTERACTIVE SUBMENUS
    # ==========================================================================
    def menu_linked_list(self):
        while True:
            print_header("PHASE 1: RESOURCE INVENTORY MANAGEMENT (LINKED LIST)")
            print(" [1] Display All Active Resources (Traverse Linked List)")
            print(" [2] Insert New Urgent Resource at Beginning (Head: O(1))")
            print(" [3] Insert Standard Resource Batch at End (Tail: O(n))")
            print(" [4] Search Resource by Resource ID (Linear Search: O(n))")
            print(" [5] Delete / Decommission Resource by Resource ID (O(n))")
            print(" [0] Return to Main Menu")
            choice = input("\nEnter Choice (0-5): ").strip()

            if choice == '1':
                print("\n--- Current Resource Inventory (Singly Linked List) ---")
                self.manifest.display()
            elif choice in ('2', '3'):
                rid = input("Enter Resource ID (e.g. RES-106): ").strip()
                name = input("Enter Resource Name: ").strip()
                category = input("Enter Category (Hydration/Nutrition/Medical/Energy/Logistics): ").strip()
                try:
                    total = int(input("Enter Total Stock Units: ").strip())
                    avail = int(input("Enter Available Units: ").strip())
                except ValueError:
                    print("   [!] Error: Total and Available units must be valid integers.")
                    continue
                unit_type = input("Enter Unit Type (e.g. Crates/Kits/Packs): ").strip() or "Units"
                urgency = input("Enter Urgency/Priority (Low/Medium/High/Critical): ").strip() or "Medium"

                record = {
                    "resource_id": rid, "name": name, "category": category,
                    "total_units": total, "allocated_units": max(0, total - avail),
                    "available_units": avail, "unit_type": unit_type, "urgency": urgency
                }
                if choice == '2':
                    self.manifest.insert_at_beginning(record)
                    print(f"   [+] Successfully inserted '{name}' at HEAD of Linked List in O(1) time.")
                else:
                    self.manifest.insert_at_end(record)
                    print(f"   [+] Successfully inserted '{name}' at TAIL of Linked List in O(n) time.")
            elif choice == '4':
                rid = input("Enter Resource ID to search: ").strip()
                found, pos = self.manifest.search(rid)
                if found:
                    print(f"\n   [FOUND at Index {pos}] Resource: {found['name']} | "
                          f"Category: {found['category']} | Available: {found['available_units']} {found.get('unit_type')}")
                else:
                    print(f"\n   [-] Resource ID '{rid}' not found in Linked List.")
            elif choice == '5':
                rid = input("Enter Resource ID to delete: ").strip()
                deleted = self.manifest.delete_by_id(rid)
                if deleted:
                    print(f"\n   [+] Successfully deleted Resource '{deleted['name']}' (ID: {rid}).")
                else:
                    print(f"\n   [-] Resource ID '{rid}' not found.")
            elif choice == '0':
                break
            else:
                print("   [!] Invalid option.")

    def menu_queue_and_stack(self):
        while True:
            print_header("PHASE 1 & 2 LINKED: REQUEST QUEUE (FIFO) & AUDIT STACK (LIFO)")
            print(" [1] Display Inbound Resource Request Queue (FIFO)")
            print(" [2] Enqueue New Structured Resource Request (Add to Rear)")
            print(" [3] Dequeue & Allocate Resource (Deducts Stock, Syncs BST, Routes Graph)")
            print(" [4] Display Resource Allocation Action Stack (LIFO Audit Trail)")
            print(" [5] Push Custom Allocation Action to History Log")
            print(" [6] Undo Most Recent Allocation Action (Pop Stack -> Restores Stock)")
            print(" [0] Return to Main Menu")
            choice = input("\nEnter Choice (0-6): ").strip()

            if choice == '1':
                self.request_queue.display()
            elif choice == '2':
                print("\n--- Available Resources in Inventory (Linked List) ---")
                self.manifest.display()
                rid = input("\nEnter Resource ID to request (e.g. RES-101, RES-103): ").strip()
                if not rid:
                    print("   [!] Resource ID cannot be empty.")
                    continue
                try:
                    qty = int(input("Enter Quantity required (units): ").strip())
                except ValueError:
                    print("   [!] Quantity must be an integer.")
                    continue

                print("\n[Manual Allocation Destination Configuration]")
                print("Registered Delivery Depots / Graph Nodes:")
                for idx, loc in enumerate(list(self.route_graph.adj_list.keys())[:8], 1):
                    print(f"  [{idx}] {loc}")
                dest = input("Enter Delivery Destination [Type custom name or press ENTER for 'Allocation Center Alpha']: ").strip()
                if not dest:
                    dest = "Allocation Center Alpha"

                # Check if custom destination needs network registration
                if dest not in self.route_graph.adj_list:
                    try:
                        conn_dist = int(input(f"   [?] New destination '{dest}' detected. Enter route distance from Central Warehouse (km) [default 22]: ").strip() or "22")
                    except ValueError:
                        conn_dist = 22
                    self.route_graph.add_route("Central Warehouse", dest, distance_km=conn_dist)
                    print(f"   [+] Registered new destination '{dest}' connected to Central Warehouse ({conn_dist} km).")

                print("\n[Manual Allocation Authority Configuration]")
                suggested_officer = self.authority_tree.get_authority_for_destination(dest)
                print(f"Hierarchy Tree Recommended Officer : {suggested_officer}")
                officer_input = input("Enter Approving Authority Officer [Press ENTER to accept recommendation or type custom authority]: ").strip()
                officer = officer_input if officer_input else suggested_officer

                urgency = input("Enter Urgency (Low/Medium/High/Critical) [default: High]: ").strip() or "High"

                req_id = f"REQ-{self.request_queue.size() + 104}"
                new_req = ResourceRequest(req_id, rid, qty, dest, officer, urgency)
                self.request_queue.enqueue(new_req)
                print(f"\n   [+] Successfully Enqueued Request to FIFO Rear:")
                print(f"       {new_req}")
                print(f"       * Manually Configured Destination : {dest}")
                print(f"       * Manually Configured Authority   : {officer}")

            elif choice == '3':
                if self.request_queue.is_empty():
                    print("   [!] Request queue is already empty.")
                    continue

                served = self.request_queue.dequeue()
                print(f"\n   [*] Processing Front FIFO Request: {served}")

                # Check if structured request or string
                if isinstance(served, ResourceRequest):
                    rid = served.resource_id
                    qty = served.quantity
                    dest = served.destination
                    officer = served.officer
                    req_id = served.request_id
                else:
                    # Fallback string parsing
                    rid = "RES-103"
                    qty = 40
                    dest = "Allocation Center Alpha"
                    officer = self.authority_tree.get_authority_for_destination(dest)
                    req_id = "REQ-LEGACY"

                # 1. LINKAGE: Deduct from Linked List Manifest
                ok, info = self.manifest.allocate_stock(rid, qty)
                if not ok:
                    print(f"   [!] ALLOCATION FAILED: {info}")
                    print("   [*] Re-enqueuing request back into Queue...")
                    self.request_queue.enqueue(served)
                    continue

                # 2. LINKAGE: Synchronize stock in BST Catalog
                self.catalog_bst.update_stock(rid, -qty)

                # 3. LINKAGE: Calculate Shortest Delivery Route on Graph (Dijkstra)
                route, dist = self.route_graph.find_shortest_route("Central Warehouse", dest)

                # 4. LINKAGE: Log allocation transaction to LIFO Action Stack
                act_id = f"ACT-{self.action_stack.size() + 101}"
                act = AllocationAction(
                    action_id=act_id,
                    request_id=req_id,
                    resource_id=rid,
                    resource_name=info["name"],
                    quantity=qty,
                    destination=dest,
                    route=route,
                    distance_km=dist,
                    officer=officer,
                    prev_avail=info["old_available"]
                )
                self.action_stack.push(act)

                # Display complete linked allocation certificate
                print("\n" + "=" * 75)
                print("   >>> [ALLOCATION & DISPATCH SUCCESSFUL] <<<")
                print("=" * 75)
                print(f"   * Resource Allocated       : {info['name']} (ID: {rid})")
                print(f"   * Units Allocated          : {qty} units")
                print(f"   * Linked List Stock Update : Available {info['old_available']} -> {info['new_available']} units (Subtracted!)")
                print(f"   * BST Catalog Synchronized : Available stock updated in O(log n) tree to {info['new_available']}")
                print(f"   * Destination Logistics    : {dest}")
                print(f"   * Approving Authority      : {officer}")
                print(f"   * Transport Pipeline Route : {' -> '.join(route)} (Total: {dist} km)")
                print(f"   * Logged to LIFO Stack     : [{act_id}] (Audit trail saved; ready for 1-click Undo)")
                print("=" * 75)

            elif choice == '4':
                self.action_stack.display()
            elif choice == '5':
                act_str = input("Enter custom allocation action description: ").strip()
                if act_str:
                    self.action_stack.push(act_str)
                    print(f"   [+] Logged action to Stack: '{act_str}'")
            elif choice == '6':
                if self.action_stack.is_empty():
                    print("   [!] Action stack is already empty. Nothing to undo.")
                    continue

                undone = self.action_stack.pop()
                if isinstance(undone, AllocationAction):
                    # 1. LINKAGE: Restore stock back to Linked List
                    ok, info = self.manifest.restore_stock(undone.resource_id, undone.quantity)
                    # 2. LINKAGE: Restore stock in BST Catalog
                    self.catalog_bst.update_stock(undone.resource_id, +undone.quantity)

                    # 3. LINKAGE: Re-enqueue the request back to Queue
                    restored_req = ResourceRequest(
                        undone.request_id, undone.resource_id, undone.quantity,
                        undone.destination, undone.officer, "High"
                    )
                    self.request_queue.enqueue(restored_req)

                    print("\n" + "=" * 75)
                    print("   <<< [UNDO / ROLLBACK EXECUTED SUCCESSFULLY] <<<")
                    print("=" * 75)
                    print(f"   * Reverted Transaction     : {undone.action_id}")
                    print(f"   * Restored Resource Units  : {undone.quantity} units of {undone.resource_name}")
                    print(f"   * Linked List Stock Update : Available {info['old_available']} -> {info['new_available']} units (Restored!)")
                    print(f"   * BST Catalog Synchronized : Available stock restored in BST to {info['new_available']}")
                    print(f"   * Re-enqueued to Queue     : {restored_req}")
                    print("=" * 75)
                else:
                    print(f"   [<<<] Reverted generic action: '{undone}'")

            elif choice == '0':
                break
            else:
                print("   [!] Invalid option.")

    def menu_expression_evaluator(self):
        print_header("PHASE 1: STACK-BASED RESOURCE DEMAND & PRIORITY EVALUATOR")
        print("In disaster logistics, resource formulas dynamically determine demand pressure and priority.")
        print("Choose a formula preset or enter a custom expression:")
        print("   [1] Formula 1: Demand Ratio          ==> ( R / A ) * 100")
        print("   [2] Formula 2: Urgency Priority Score ==> ( U * 20 ) + ( ( R / A ) * 50 )")
        print("   [3] Formula 1: Direct Demand Ratio    ==> R / A")
        print("   [4] Custom Infix Formula\n")

        choice = input("Select formula preset [1-4, default: 1]: ").strip()
        if choice == '2':
            infix_expr = "( U * 20 ) + ( ( R / A ) * 50 )"
        elif choice == '3':
            infix_expr = "R / A"
        elif choice == '4':
            infix_expr = input("Enter custom Infix Formula: ").strip() or "( R / A ) * 100"
        else:
            infix_expr = "( R / A ) * 100"

        postfix = ResourceFormulaEvaluator.infix_to_postfix(infix_expr)
        print(f"\n   Infix Expression  : {infix_expr}")
        print(f"   Converted Postfix : {postfix}")

        print("\n--- LINK WITH LINKED LIST INVENTORY (AVAILABLE STOCK A) ---")
        self.manifest.display()
        rid_input = input("\nEnter Resource ID to auto-fill Available Stock (A) [or press ENTER for RES-103]: ").strip() or "RES-103"
        found_res, _ = self.manifest.search(rid_input)
        default_avail = found_res.get("available_units", 255) if found_res else 255
        res_name = found_res.get("name", rid_input) if found_res else rid_input

        try:
            r_val = float(input(f"Enter Requested Quantity (R) [default: 120]: ").strip() or "120")
            a_val = float(input(f"Enter Available Stock (A) [Linked List default: {default_avail}]: ").strip() or str(default_avail))
            u_val = float(input("Enter Urgency Level (U: 1-5) [default: 4]: ").strip() or "4")
        except ValueError:
            print("   [!] Invalid number entered.")
            return

        variables = {"R": r_val, "A": a_val, "U": u_val, "B": r_val}
        try:
            result = ResourceFormulaEvaluator.evaluate_postfix(postfix, variables)
            if "U" in infix_expr:
                print(f"\n   [RESULT] Evaluated Urgency Priority Score: {result:.1f} Priority Points")
            elif "* 100" in infix_expr:
                print(f"\n   [RESULT] Evaluated Demand Ratio: {result:.1f}%")
            else:
                print(f"\n   [RESULT] Evaluated Metric Output: {result:.3f}")

            # CRITICAL LINK: Connect calculated demand directly to Request Queue
            ask_enqueue = input("\n[?] Enqueue request with these evaluated parameters into FIFO Queue? (y/N): ").strip().lower()
            if ask_enqueue == 'y':
                dest = input("Enter Destination Center [default: Allocation Center Alpha]: ").strip() or "Allocation Center Alpha"
                officer = self.authority_tree.get_authority_for_destination(dest)
                urgency_label = "Critical" if u_val >= 4 else ("High" if u_val >= 3 else "Medium")
                req_id = f"REQ-D{int(r_val)}"
                new_req = ResourceRequest(req_id, rid_input, int(r_val), dest, officer, urgency_label)
                self.request_queue.enqueue(new_req)
                print(f"   [+] Quota request enqueued into FIFO Queue successfully: {new_req}")
        except Exception as e:
            print(f"   [!] Error evaluating expression: {e}")

    def menu_efficiency_comparison(self):
        print_header("PHASE 1: EFFICIENCY ANALYSIS (ITERATIVE VS RECURSIVE)")
        print("Calculating Total Available Resource Stock across the Singly Linked List...")
        iter_sum, iter_steps = EfficiencyBenchmark.sum_resources_iterative(self.manifest.head)
        rec_sum, rec_depth = EfficiencyBenchmark.sum_resources_recursive(self.manifest.head)

        print(f"\n   [*] Iterative Calculation:")
        print(f"       Total Available Units : {iter_sum}")
        print(f"       Iterations/Steps      : {iter_steps}")
        print(f"       Time Complexity       : O(n)")
        print(f"       Auxiliary Space       : O(1) [Optimal: No recursion stack overhead]")

        print(f"\n   [*] Recursive Calculation:")
        print(f"       Total Available Units : {rec_sum}")
        print(f"       Call Stack Depth      : {rec_depth}")
        print(f"       Time Complexity       : O(n)")
        print(f"       Auxiliary Space       : O(n) [Higher memory footprint on large datasets]")

    def menu_command_hierarchy(self):
        while True:
            print_header("PHASE 2: RESOURCE ALLOCATION AUTHORITY HIERARCHY (BINARY TREE)")
            print(" [1] Display Hierarchy Tree & Traversals (Preorder, Inorder, Postorder)")
            print(" [2] Manually Insert New Allocation Authority Officer Node")
            print(" [0] Return to Main Menu")
            choice = input("\nEnter Choice (0-2): ").strip()

            if choice == '1':
                print("\nVisual Hierarchy of Logistics Authority:")
                self.authority_tree.print_tree_structure()

                print("\n--- Binary Tree Traversals ---")
                print("\n1. Preorder Traversal (Top-Down Quota Distribution: Root -> Left -> Right):")
                for i, val in enumerate(self.authority_tree.preorder_traversal(self.authority_tree.root), 1):
                    print(f"   [{i}] {val}")

                print("\n2. Inorder Traversal (Symmetrical Sector Stock Auditing: Left -> Root -> Right):")
                for i, val in enumerate(self.authority_tree.inorder_traversal(self.authority_tree.root), 1):
                    print(f"   [{i}] {val}")

                print("\n3. Postorder Traversal (Bottom-Up Replenishment Clearance: Left -> Right -> Root):")
                for i, val in enumerate(self.authority_tree.postorder_traversal(self.authority_tree.root), 1):
                    print(f"   [{i}] {val}")

            elif choice == '2':
                print("\n--- Manually Insert Authority Node into Binary Command Tree ---")
                officers = self.authority_tree.get_all_officers()
                print("Existing Officers in Hierarchy:")
                for idx, (role, name, loc) in enumerate(officers, 1):
                    print(f"  [{idx}] {name} ({role}) - {loc}")

                parent_query = input("\nEnter Parent Officer Name or Role: ").strip()
                side = input("Insert as child (left/right) [default: left]: ").strip() or "left"
                role = input("Enter Authority Role (e.g. Eastern Hub Director): ").strip()
                name = input("Enter Officer Name (e.g. Maj. Priya): ").strip()
                jurisdiction = input("Enter Jurisdiction / Sector (e.g. East Allocation Sector): ").strip()

                if not (parent_query and role and name and jurisdiction):
                    print("   [!] All fields are required.")
                    continue

                ok, res = self.authority_tree.insert_authority(parent_query, side, role, name, jurisdiction)
                if ok:
                    print(f"\n   [+] Successfully inserted authority node: {res}")
                else:
                    print(f"\n   [!] Insertion failed: {res}")

            elif choice == '0':
                break
            else:
                print("   [!] Invalid option.")

    def menu_logistics_graph(self):
        while True:
            print_header("PHASE 2: RESOURCE DISTRIBUTION NETWORK (GRAPH & BFS/DFS)")
            print(" [1] Display Distribution Network & Adjacency List")
            print(" [2] Run BFS & DFS Network Traversals")
            print(" [3] Manually Add New Delivery Destination / Depot Node")
            print(" [4] Manually Connect Transport Route (Edge)")
            print(" [0] Return to Main Menu")
            choice = input("\nEnter Choice (0-4): ").strip()

            if choice == '1':
                self.route_graph.display_network()

            elif choice == '2':
                start = input("\nEnter Starting Location [Press ENTER for 'Central Warehouse']: ").strip()
                if not start:
                    start = "Central Warehouse"

                if start not in self.route_graph.adj_list:
                    print(f"   [!] Location '{start}' is not in the network.")
                    continue

                print(f"\n[*] Breadth-First Search (BFS) [Level-by-Level Dispatch] from '{start}':")
                bfs_order, levels = self.route_graph.bfs(start)
                print("    Dispatch Order: " + " -> ".join(bfs_order))
                print("    Hop Tiers:")
                for loc, lvl in levels.items():
                    print(f"      - {loc:<28} : Level {lvl} Allocation Tier")

                print(f"\n[*] Depth-First Search (DFS) [Deep Route Reconnaissance] from '{start}':")
                dfs_order = self.route_graph.dfs(start)
                print("    Reconnaissance Order: " + " -> ".join(dfs_order))

            elif choice == '3':
                name = input("\nEnter New Destination / Depot Name: ").strip()
                if not name:
                    print("   [!] Name cannot be empty.")
                    continue
                if name in self.route_graph.adj_list:
                    print(f"   [!] Location '{name}' already exists in network.")
                    continue
                self.route_graph.add_location(name)
                print(f"   [+] Location '{name}' added to network vertices.")

                # Prompt to connect route to an existing hub
                connect = input(f"Connect '{name}' to Central Warehouse? (y/n) [y]: ").strip().lower()
                if connect != 'n':
                    try:
                        dist = int(input("Enter distance in km [default 20]: ").strip() or "20")
                    except ValueError:
                        dist = 20
                    self.route_graph.add_route("Central Warehouse", name, dist)
                    print(f"   [+] Route linked: Central Warehouse <--> {name} ({dist} km).")

            elif choice == '4':
                u = input("\nEnter Origin Location: ").strip()
                v = input("Enter Destination Location: ").strip()
                try:
                    dist = int(input("Enter Route Distance (km): ").strip())
                except ValueError:
                    print("   [!] Distance must be an integer.")
                    continue
                self.route_graph.add_route(u, v, dist)
                print(f"   [+] Route linked: {u} <--> {v} ({dist} km).")

            elif choice == '0':
                break
            else:
                print("   [!] Invalid option.")

    # ==========================================================================
    # PHASE 3 INTERACTIVE SUBMENUS (SEARCHING, SORTING, WORKFLOW, HEAPS)
    # ==========================================================================
    def menu_phase3_search(self):
        while True:
            print_header("PHASE 3: SEARCHING ALGORITHMS (LINEAR vs. BINARY SEARCH)")
            print(" [1] Display Disaster Resource Dataset (Unsorted / Raw)")
            print(" [2] Linear Search by Resource ID (O(n) - Works on Unsorted Data)")
            print(" [3] Linear Search by Resource Keyword/Name (Substring Matching)")
            print(" [4] Binary Search by Numeric Resource ID (O(log n) - Requires Sorted Catalog)")
            print(" [5] Run Side-by-Side Comparison Benchmark (Linear Search vs. Binary Search)")
            print(" [0] Return to Main Menu")
            choice = input("\nEnter Choice (0-5): ").strip()

            if choice == '1':
                print("\n--- Raw Disaster Inventory Records ---")
                for r in SAMPLE_DISASTER_RESOURCES:
                    print(f"   [{r['resource_id']}] #{r['id_num']:<3} | {r['name']:<28} | Category: {r['category']:<15} | Avail: {r['available_units']:>4} {r['unit_type']}")
            elif choice == '2':
                target = input("Enter Resource ID to search linearly (e.g. RES-103 or 106): ").strip()
                item, idx, comps = LinearSearchEngine.search_by_id(SAMPLE_DISASTER_RESOURCES, target)
                if item:
                    print(f"\n   [FOUND at Index {idx}] in {comps} comparison(s):")
                    print(f"   Name: {item['name']} | Category: {item['category']} | Bay: {item['warehouse_bay']} | Stock: {item['available_units']} {item['unit_type']}")
                else:
                    print(f"\n   [-] Resource '{target}' not found after {comps} comparisons across dataset.")
            elif choice == '3':
                keyword = input("Enter search keyword (e.g. water, kit, oxygen): ").strip()
                matches, comps = LinearSearchEngine.search_by_name(SAMPLE_DISASTER_RESOURCES, keyword)
                print(f"\n   Found {len(matches)} match(es) for '{keyword}' after scanning {comps} elements:")
                for idx, item in matches:
                    print(f"   - Index {idx}: [{item['resource_id']}] {item['name']} ({item['available_units']} {item['unit_type']} available)")
            elif choice == '4':
                target_str = input("Enter Resource ID (e.g. RES-103 or 103) or Name (e.g. Water) to binary search: ").strip()
                if not target_str:
                    print("   [!] Target cannot be empty.")
                    continue

                # Check if target contains numeric ID
                parsed_id = BinarySearchEngine.extract_id_num(target_str)
                if parsed_id is not None:
                    sorted_data = MergeSort.sort(SAMPLE_DISASTER_RESOURCES, key_fn=lambda x: x["id_num"])
                    print(f"\n   [PRECONDITION ENFORCED] Catalog sorted by numeric ID: {[x['id_num'] for x in sorted_data]}")
                    item, idx, comps, trace = BinarySearchEngine.binary_search_by_id_iterative(sorted_data, parsed_id)
                else:
                    # Binary search on alphabetically sorted commodity names
                    sorted_data = MergeSort.sort(SAMPLE_DISASTER_RESOURCES, key_fn=lambda x: x["name"].lower())
                    print(f"\n   [PRECONDITION ENFORCED] Catalog sorted alphabetically by Name: {[x['name'] for x in sorted_data]}")
                    item, idx, comps, trace = BinarySearchEngine.binary_search_by_name(sorted_data, target_str)

                if item:
                    print(f"\n   [FOUND at Sorted Index {idx}] in only {comps} comparison(s) via Divide-and-Conquer:")
                    print(f"   Name: {item['name']} | ID: {item['resource_id']} (#{item['id_num']}) | Stock: {item['available_units']} {item['unit_type']}")
                    print("\n   Binary Search Iteration Trace Log:")
                    print(f"   {'-'*75}")
                    for step in trace:
                        mid_info = step.get('mid_value')
                        print(f"     Iteration {step['iteration']}: Range [{step['low_idx']}..{step['high_idx']}] -> Mid [{step['mid_idx']}] ({mid_info}) vs Target '{step['target']}'")
                    print(f"   {'-'*75}")
                else:
                    print(f"\n   [-] Target '{target_str}' not found in catalog after {comps} logarithmic comparisons.")
            elif choice == '5':
                SearchAndSortBenchmark.compare_linear_vs_binary(SAMPLE_DISASTER_RESOURCES, target_id_num=107)
            elif choice == '0':
                break
            else:
                print("   [!] Invalid option.")

    def menu_phase3_sort(self):
        while True:
            print_header("PHASE 3: SORTING TECHNIQUES (MERGE SORT, QUICK SORT, INSERTION SORT)")
            print(" [1] Merge Sort: Sort Resources by Available Units (Ascending - Shortage Detection)")
            print(" [2] Quick Sort: Sort Resources by Urgency Score (Descending - Critical Care Dispatch)")
            print(" [3] Insertion Sort: Sort by Resource ID (Canonical Pre-Binary Search Sort)")
            print(" [0] Return to Main Menu")
            choice = input("\nEnter Choice (0-3): ").strip()

            if choice == '1':
                metrics = {"splits": 0, "merges": 0, "comparisons": 0}
                sorted_list = MergeSort.sort(
                    SAMPLE_DISASTER_RESOURCES,
                    key_fn=lambda x: x["available_units"],
                    reverse=False,
                    metrics=metrics
                )
                print(f"\n--- Merge Sort Results (Ascending Stock: {metrics['comparisons']} comps, {metrics['splits']} splits) ---")
                for rank, r in enumerate(sorted_list, 1):
                    print(f"  #{rank:02d} | [{r['resource_id']}] {r['name']:<28} | Avail: {r['available_units']:>4} {r['unit_type']:<15} | Urgency: {r['urgency']}")
            elif choice == '2':
                sorted_list, metrics = QuickSort.sort(
                    SAMPLE_DISASTER_RESOURCES,
                    key_fn=lambda x: x["urgency_score"],
                    reverse=True
                )
                print(f"\n--- Quick Sort Results (Descending Urgency: {metrics['comparisons']} comps, {metrics['swaps']} swaps) ---")
                for rank, r in enumerate(sorted_list, 1):
                    print(f"  #{rank:02d} | [{r['resource_id']}] {r['name']:<28} | Urgency: {r['urgency']:<8} (Score: {r['urgency_score']}) | Bay: {r['warehouse_bay']}")
            elif choice == '3':
                sorted_list, metrics = InsertionSort.sort(
                    SAMPLE_DISASTER_RESOURCES,
                    key_fn=lambda x: x["id_num"],
                    reverse=False
                )
                print(f"\n--- Insertion Sort Results (Ascending ID: {metrics['comparisons']} comps, {metrics['shifts']} shifts) ---")
                for rank, r in enumerate(sorted_list, 1):
                    print(f"  #{rank:02d} | ID #{r['id_num']:<3} [{r['resource_id']}] {r['name']:<28} | Category: {r['category']}")
            elif choice == '0':
                break
            else:
                print("   [!] Invalid option.")

    def menu_phase3_workflow(self):
        print_header("PHASE 3: DISASTER DATA ANALYSIS WORKFLOW PIPELINE")
        threshold_str = input("Enter Reserve Safety Threshold in units [default 300]: ").strip()
        try:
            threshold = int(threshold_str) if threshold_str else 300
        except ValueError:
            threshold = 300

        workflow = DisasterDataAnalysisWorkflow(SAMPLE_DISASTER_RESOURCES)
        workflow.run_complete_analysis_pipeline(critical_stock_threshold=threshold)
        input("\nPress ENTER to return to Main Menu...")

    def menu_phase3_heaps(self):
        while True:
            print_header("PHASE 3: HEAP & PRIORITY-BASED PROCESSING (MIN-HEAP & MAX-HEAP)")
            print(" [1] Display Resource Replenishment Min-Heap (Array State)")
            print(" [2] Peek Minimum Stock Resource (O(1) Most Depleted Commodity)")
            print(" [3] Extract Min-Stock Resource to Initiate Depot Resupply (O(log n))")
            print(" [4] Display Emergency Request Dispatch Max-Heap (Priority Order)")
            print(" [5] Enqueue New Emergency Request into Max-Heap")
            print(" [6] Dispatch Highest-Priority Emergency Request (Extract Max: O(log n))")
            print(" [0] Return to Main Menu")
            choice = input("\nEnter Choice (0-6): ").strip()

            if choice == '1':
                self.min_heap.display()
            elif choice == '2':
                top = self.min_heap.peek()
                if top:
                    print(f"\n   [PEEK O(1)] Lowest Available Stock: '{top['name']}' ({top['available_units']} {top['unit_type']} in {top['warehouse_bay']})")
                else:
                    print("\n   [!] Min-Heap is empty.")
            elif choice == '3':
                extracted = self.min_heap.extract_min()
                if extracted:
                    print(f"\n   [EXTRACT-MIN O(log n)] Initiating Emergency Replenishment Requisition:")
                    print(f"   Resource: {extracted['name']} | Remaining Stock: {extracted['available_units']} {extracted['unit_type']}")
                    print(f"   Target Bay: {extracted['warehouse_bay']} | Category: {extracted['category']}")
                else:
                    print("\n   [!] Min-Heap is empty.")
            elif choice == '4':
                self.max_heap.display()
            elif choice == '5':
                name = input("Enter Commodity Name (e.g. Blood Units / Oxygen): ").strip()
                try:
                    qty = int(input("Enter Quantity Needed: ").strip())
                except ValueError:
                    qty = 20
                dest = input("Enter Field Destination (e.g. Triage Center 1): ").strip() or "Triage Center 1"
                urg = input("Enter Urgency (Critical / High / Medium / Low): ").strip() or "High"
                req_obj = {
                    "request_id": f"REQ-{self.max_heap.size() + 210}",
                    "name": name,
                    "quantity": qty,
                    "destination": dest,
                    "urgency": urg
                }
                self.max_heap.insert(req_obj)
                print(f"   [+] Enqueued Emergency Request into Max-Heap with Priority Score: {self.max_heap.calculate_priority_score(req_obj)} pts.")
            elif choice == '6':
                highest = self.max_heap.extract_max()
                if highest:
                    print(f"\n   [EXTRACT-MAX O(log n)] DISPATCHING HIGHEST PRIORITY RELIEF:")
                    print(f"   Request ID     : {highest['request_id']}")
                    print(f"   Priority Score : {highest['score']} pts ({highest['urgency']} Urgency)")
                    print(f"   Supplies       : {highest['quantity']} units of '{highest['name']}'")
                    print(f"   Destination    : {highest['destination']}")
                else:
                    print("\n   [!] Max-Heap is empty.")
            elif choice == '0':
                break
            else:
                print("   [!] Invalid option.")

    # ==========================================================================
    # PHASE 4: DATA OPTIMIZATION MENUS (GREEDY, DP, BACKTRACKING)
    # ==========================================================================
    def menu_phase4_greedy(self):
        while True:
            print_header("PHASE 4: GREEDY OPTIMIZATION (FRACTIONAL CARGO & MISSIONS)")
            print("   [1] Run Greedy Fractional Knapsack for Cargo Aircraft (Payload Loading)")
            print("   [2] Run Greedy Activity Selection for Emergency Airlift Mission Corridors")
            print("   [3] View Raw Bulk Relief Commodities Dataset")
            print("   [0] Return to Main Menu")

            choice = input("\nEnter Choice: ").strip()
            if choice == '1':
                try:
                    cap_input = input("Enter Aircraft Payload Capacity in kg [default: 250]: ").strip()
                    cap = float(cap_input) if cap_input else 250.0
                except ValueError:
                    cap = 250.0
                res = GreedyCargoOptimizer.optimize_cargo_load(DRAS_CORE_COMMODITIES, cap)
                print(f"\n[+] Greedy Fractional Knapsack Results for Aircraft Capacity: {cap} kg")
                print(f"    - Total Weight Loaded   : {res['total_weight_loaded_kg']} kg ({res['capacity_utilized_pct']}% utilized)")
                print(f"    - Total Urgency Captured : {res['total_value_achieved']} points")
                print(f"    - Commodities Loaded     : {res['items_packed_count']} batches")
                print("\n    Packed Commodities Breakdown:")
                for it in res["packed_items"]:
                    print(f"      • [{it['resource_id']}] {it['name']:<26} | Fraction: {it['fraction_pct']:>5.1f}% | "
                          f"Weight: {it['weight_taken_kg']:>5.1f} kg | Value: +{it['value_gained']:>5.1f} | Bay: {it['warehouse_bay']}")
            elif choice == '2':
                m_res = GreedyMissionScheduler.schedule_missions(LOGISTICS_GRAPH_MISSIONS)
                print(f"\n[+] Greedy Mission Scheduling Results (Phase 2 Delivery Corridors):")
                print(f"    - Requested Missions: {m_res['requested_count']}")
                print(f"    - Approved Missions : {m_res['approved_count']}")
                for m in m_res["approved_missions"]:
                    print(f"      -> [{m['mission_id']}] To: {m['route_destination']:<24} Window: {m['corridor_start']}:00 - {m['corridor_end']}:00 ({m['aircraft']})")
            elif choice == '3':
                print(f"\n{'ID':<8} | {'Name':<28} | {'Weight/Unit':<12} | {'Urgency':<10} | Warehouse Bay")
                print("-" * 75)
                for c in DRAS_CORE_COMMODITIES:
                    print(f"{c['resource_id']:<8} | {c['name']:<28} | {c['weight_kg_per_unit']:>8} kg | {c['urgency']:<10} | {c['warehouse_bay']}")
            elif choice == '0':
                break
            else:
                print("   [!] Invalid option.")



    def run_end_to_end_demo(self):
        """
        CRITICAL LINKAGE DEMONSTRATION:
        Walks through all data structures working together in an unbroken disaster response pipeline:
        1. Stack Demand Evaluator: Calculates required medical quota via infix-to-postfix.
        2. FIFO Request Queue: Enqueues request for destination center.
        3. Singly Linked List: Searches live inventory and checks available units.
        4. BST Resource Catalog: Fast O(log n) lookup before allocation.
        5. Dequeue & Allocation: Subtracts stock from Linked List and synchronizes BST.
        6. Command Hierarchy (Binary Tree): Validates authority approval.
        7. Distribution Graph: Computes shortest delivery route via Dijkstra.
        8. LIFO Action Stack: Logs allocation transaction and executes Undo to restore stock!
        """
        print_header("END-TO-END INTERCONNECTED DISASTER ALLOCATION PIPELINE")
        print("Tracing the complete lifecycle of a resource request across all Phase 1 & 2 structures:\n")

        # STEP 1: Demand & Priority Evaluation (Stack Shunting-Yard)
        print("[STEP 1: Stack Shunting-Yard: Demand Ratio & Urgency Priority Evaluation]")
        formula_f1 = "( R / A ) * 100"
        formula_f2 = "( U * 20 ) + ( ( R / A ) * 50 )"
        postfix_f1 = ResourceFormulaEvaluator.infix_to_postfix(formula_f1)
        postfix_f2 = ResourceFormulaEvaluator.infix_to_postfix(formula_f2)
        r_val, a_val, u_val = 40, 255, 4
        ratio = ResourceFormulaEvaluator.evaluate_postfix(postfix_f1, {"R": r_val, "A": a_val})
        priority_score = ResourceFormulaEvaluator.evaluate_postfix(postfix_f2, {"U": u_val, "R": r_val, "A": a_val})
        print(f"  Formula 1 (Demand Ratio)     : {formula_f1} ==> {postfix_f1}")
        print(f"  Formula 2 (Urgency Priority) : {formula_f2} ==> {postfix_f2}")
        print(f"  Variables : Requested R={r_val}, Available A={a_val}, Urgency U={u_val}")
        print(f"  Evaluated Demand Ratio: {ratio:.1f}% | Priority Score: {priority_score:.1f} Points\n")

        # STEP 2: Inbound Request Enqueue (FIFO Queue)
        print("[STEP 2: Enqueuing Demand into Inbound Request Queue (FIFO)]")
        target_res_id = "RES-103"
        target_dest = "Allocation Center Alpha"
        officer = self.authority_tree.get_authority_for_destination(target_dest)
        req = ResourceRequest("REQ-DEMO-99", target_res_id, r_val, target_dest, officer, "Critical")
        self.request_queue.enqueue(req)
        print(f"  Enqueued  : {req}\n")

        # STEP 3: Inventory Audit (Linked List & BST)
        print("[STEP 3: Pre-Allocation Inventory Verification (Linked List & BST)]")
        ll_node, _ = self.manifest.search(target_res_id)
        bst_node, comps = self.catalog_bst.search(target_res_id)
        print(f"  Linked List Available : {ll_node['available_units']} units of {ll_node['name']}")
        print(f"  BST Catalog Available : {bst_node.available_stock} units (Found in {comps} comparisons, O(log n))\n")

        # STEP 4: Dequeue Request & Live Stock Deduction
        print("[STEP 4: Dequeue Request & Subtract Stock from Inventory]")
        served = self.request_queue.dequeue()
        ok, alloc_info = self.manifest.allocate_stock(served.resource_id, served.quantity)
        self.catalog_bst.update_stock(served.resource_id, -served.quantity)
        print(f"  Served Request        : {served}")
        print(f"  Linked List Stock Subtracted : {alloc_info['old_available']} -> {alloc_info['new_available']} units available")
        bst_node_after, _ = self.catalog_bst.search(target_res_id)
        print(f"  BST Synchronized      : Available units updated in BST to {bst_node_after.available_stock}\n")

        # STEP 5: Authority Approval (Binary Tree)
        print("[STEP 5: Authority Chain Clearance (Binary Tree)]")
        print(f"  Destination Sector    : {target_dest}")
        print(f"  Jurisdiction Officer  : {officer}\n")

        # STEP 6: Distribution Route Routing (Graph Dijkstra)
        print("[STEP 6: Logistics Distribution Route Optimization (Graph)]")
        route, dist = self.route_graph.find_shortest_route("Central Warehouse", target_dest)
        print(f"  Origin                : Central Warehouse")
        print(f"  Destination           : {target_dest}")
        print(f"  Shortest Pipeline     : {' -> '.join(route)}")
        print(f"  Transport Distance    : {dist} km\n")

        # STEP 7: Audit Logging (LIFO Stack) & Undo Demonstration
        print("[STEP 7: Audit Trail Logging (LIFO Stack) & Live Rollback]")
        action = AllocationAction(
            "ACT-DEMO-99", served.request_id, served.resource_id, alloc_info['name'],
            served.quantity, served.destination, route, dist, officer, alloc_info['old_available']
        )
        self.action_stack.push(action)
        print(f"  Logged Action to Stack: {action}")
        print("\n  Now Executing UNDO (Pop Stack) to demonstrate Stock Restoration...")
        undone = self.action_stack.pop()
        self.manifest.restore_stock(undone.resource_id, undone.quantity)
        self.catalog_bst.update_stock(undone.resource_id, +undone.quantity)
        restored_node, _ = self.manifest.search(target_res_id)
        print(f"  Reverted Transaction  : {undone.action_id} ({undone.quantity} units)")
        print(f"  Linked List Stock     : Fully Restored to {restored_node['available_units']} units!")
        print(f"  BST Catalog Stock     : Fully Restored to {restored_node['available_units']} units!")
        print("\n" + "=" * 78)
        print(" [CONCLUSION] All Phase 1 & 2 components operate as a linked, unified system!")
        print("=" * 78)

    # ==========================================================================
    # MAIN APPLICATION LOOP
    # ==========================================================================
    def run(self):
        while True:
            print_header("DISASTER RESOURCE ALLOCATION SYSTEM (DRAS)")
            print(" Pure Resource Allocation with Fundamental Data Structures & Algorithms\n")
            print(" ===== PHASE 1: CORE DATA HANDLING (LINEAR STRUCTURES) =====")
            print("   [1] Manage Resource Inventory Manifest (Singly Linked List)")
            print("   [2] Resource Request Queue (FIFO) & Allocation Audit Log (LIFO Stack)")
            print("   [3] Calculate Dynamic Allocation Quota via Infix-to-Postfix Evaluator")
            print("   [4] Analyze Algorithm Efficiency (Iterative vs. Recursive Stock Sum)")
            print("   [5] Run Full Automated Demo for Phase 1")
            print("\n ===== PHASE 2: STRUCTURED DATA REPRESENTATION =====")
            print("   [6] Resource Allocation Authority Hierarchy (Binary Tree)")
            print("   [7] Search & Manage Resource Catalog in O(log n) (Binary Search Tree)")
            print("   [8] Logistics Distribution Network & Delivery Pipelines (Graph BFS / DFS)")
            print("   [9] Run Full Automated Demo for Phase 2")
            print("\n ===== PHASE 3: DATA PROCESSING (SEARCHING & SORTING) =====")
            print("   [10] Linear Search & Binary Search with Performance Benchmark")
            print("   [11] Sorting Algorithms: Merge Sort, Quick Sort & Insertion Sort")
            print("   [12] Execute End-to-End Disaster Data Analysis Workflow")
            print("   [13] Priority-Based Processing: Replenishment Min-Heap & Dispatch Max-Heap")
            print("   [14] Run Full Automated Demo for Phase 3")
            print("\n ===== PHASE 4: DATA OPTIMIZATION (GREEDY APPROACH) =====")
            print("   [15] Greedy Cargo Load (Fractional Knapsack) & Airlift Mission Scheduling")
            print("   [16] Run Full Automated Demo for Phase 4")
            print("\n ===== FULL SUITE & INTERCONNECTED PIPELINE =====")
            print("   [E] Run Complete End-to-End Interconnected Workflow Demonstration")
            print("   [A] Run Automated Standalone Tests for All Phases (Phase 1, 2, 3 & 4)")
            print("   [0] Exit Application")

            choice = input("\nEnter Choice: ").strip().upper()

            if choice == '1':
                self.menu_linked_list()
            elif choice == '2':
                self.menu_queue_and_stack()
            elif choice == '3':
                self.menu_expression_evaluator()
            elif choice == '4':
                self.menu_efficiency_comparison()
            elif choice == '5':
                run_phase1_demo()
            elif choice == '6':
                self.menu_command_hierarchy()
            elif choice == '7':
                self.menu_resource_bst()
            elif choice == '8':
                self.menu_logistics_graph()
            elif choice == '9':
                run_phase2_demo()
            elif choice == '10':
                self.menu_phase3_search()
            elif choice == '11':
                self.menu_phase3_sort()
            elif choice == '12':
                self.menu_phase3_workflow()
            elif choice == '13':
                self.menu_phase3_heaps()
            elif choice == '14':
                run_phase3_demo()
            elif choice == '15':
                self.menu_phase4_greedy()
            elif choice in ('16', '19'):
                run_phase4_demo()
            elif choice == 'E':
                self.run_end_to_end_demo()
            elif choice == 'A':
                run_phase1_demo()
                run_phase2_demo()
                run_phase3_demo()
                run_phase4_demo()
            elif choice == '0':
                print("\nExiting Disaster Resource Allocation System. Stay prepared!")
                sys.exit(0)
            else:
                print("   [!] Invalid choice. Please select an option from the menu.")



if __name__ == "__main__":
    app = ResourceAllocationSystemApp()
    app.run()
