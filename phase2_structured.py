"""
================================================================================
DISASTER RESOURCE ALLOCATION SYSTEM (DRAS)
PHASE 2: Structured Data Representation (CLO2)
================================================================================
Syllabus Topics Implemented:
1. Implementing binary tree for hierarchical resource allocation authority
2. Performing basic tree traversals (Preorder, Inorder, Postorder)
3. Implementing binary search tree (BST) for O(log n) resource catalog lookups
4. Introducing graph representation (adjacency list) for resource distribution
5. Performing graph traversal methods (BFS & DFS dispatch simulations)
================================================================================
"""

from collections import deque
import re
import heapq


# ==============================================================================
# TOPIC 1 & 2: BINARY TREE & TRAVERSALS (Resource Allocation Authority Hierarchy)
# ==============================================================================
class ResourceAuthorityNode:
    """Node representing an authority tier in the Resource Allocation Chain of Command."""
    def __init__(self, role, officer_name, jurisdiction):
        self.role = role                      # e.g., Global Resource Director, Regional Hub Lead
        self.officer_name = officer_name      # Logistics Officer in charge
        self.jurisdiction = jurisdiction      # Assigned distribution sector or hub
        self.left = None                      # Left subordinate allocation center
        self.right = None                     # Right subordinate allocation center

    def __str__(self):
        return f"{self.role} [{self.officer_name}] - {self.jurisdiction}"


class ResourceAllocationTree:
    """
    Binary Tree representing the hierarchical resource allocation authority structure.
    Root: Global Resource Director
    Branches: Regional Allocation Hubs and Local Distribution Depots
    """
    def __init__(self):
        self.root = None

    def build_sample_hierarchy(self):
        """Constructs a sample resource allocation command hierarchy."""
        self.root = ResourceAuthorityNode("Global Resource Director", "Dr. Mitchell", "Logistics Headquarters")

        # Level 1: Regional Hub Directors
        self.root.left = ResourceAuthorityNode("Northern Hub Director", "Col. Vance", "North Allocation Sector")
        self.root.right = ResourceAuthorityNode("Southern Hub Director", "Col. Chen", "South Allocation Sector")

        # Level 2 (Northern Subordinates)
        self.root.left.left = ResourceAuthorityNode("Coastline Distribution Lead", "Maj. Arun", "Coastal Depot Alpha")
        self.root.left.right = ResourceAuthorityNode("Highland Logistics Lead", "Capt. Neha", "Mountain Depot Gamma")

        # Level 2 (Southern Subordinates)
        self.root.right.left = ResourceAuthorityNode("River Valley Logistics Lead", "Capt. Vikram", "Riverbank Depot Beta")
        self.root.right.right = ResourceAuthorityNode("Transit Hub Allocation Lead", "Lt. Sneha", "Metro Central Depot Delta")

    # 1. Preorder Traversal: Root -> Left -> Right
    # Real-world meaning: Top-down dissemination of resource allocation quotas & mandates
    def preorder_traversal(self, node, result=None):
        if result is None:
            result = []
        if node:
            result.append(str(node))
            self.preorder_traversal(node.left, result)
            self.preorder_traversal(node.right, result)
        return result

    # 2. Inorder Traversal: Left -> Root -> Right
    # Real-world meaning: Symmetrical cross-sector stock balance auditing & verification
    def inorder_traversal(self, node, result=None):
        if result is None:
            result = []
        if node:
            self.inorder_traversal(node.left, result)
            result.append(str(node))
            self.inorder_traversal(node.right, result)
        return result

    # 3. Postorder Traversal: Left -> Right -> Root
    # Real-world meaning: Bottom-up stock readiness clearance & replenishment requests
    def postorder_traversal(self, node, result=None):
        if result is None:
            result = []
        if node:
            self.postorder_traversal(node.left, result)
            self.postorder_traversal(node.right, result)
            result.append(str(node))
        return result

    def get_authority_for_destination(self, destination):
        """
        CRITICAL LINK: Connects the Command Tree with resource allocations.
        Identifies the commanding officer and authority tier responsible
        for authorizing delivery to a specific distribution destination.
        """
        dest_lower = str(destination).lower()
        if "alpha" in dest_lower or "coast" in dest_lower:
            return "Maj. Arun [Coastline Distribution Lead] (Northern Sector)"
        elif "beta" in dest_lower or "highland" in dest_lower or "mountain" in dest_lower:
            return "Capt. Neha [Highland Logistics Lead] (Northern Sector)"
        elif "gamma" in dest_lower or "river" in dest_lower:
            return "Capt. Vikram [River Valley Logistics Lead] (Southern Sector)"
        elif "delta" in dest_lower or "metro" in dest_lower or "transit" in dest_lower:
            return "Lt. Sneha [Transit Hub Allocation Lead] (Southern Sector)"
        elif "north" in dest_lower:
            return "Col. Vance [Northern Hub Director]"
        elif "south" in dest_lower:
            return "Col. Chen [Southern Hub Director]"
        else:
            return "Dr. Mitchell [Global Resource Director] (HQ Command)"

    def insert_authority(self, parent_query, side, role, officer_name, jurisdiction):
        """
        Allows manually adding an authority officer node under a designated parent node.
        side: 'left' or 'right'
        """
        parent = self._find_node(self.root, parent_query)
        if not parent:
            return False, f"Parent officer/role '{parent_query}' not found in command tree."

        new_node = ResourceAuthorityNode(role, officer_name, jurisdiction)
        if str(side).lower() == 'left':
            if parent.left:
                return False, f"Left child of '{parent.officer_name}' is already assigned to '{parent.left.officer_name}'."
            parent.left = new_node
        else:
            if parent.right:
                return False, f"Right child of '{parent.officer_name}' is already assigned to '{parent.right.officer_name}'."
            parent.right = new_node
        return True, new_node

    def _find_node(self, current, query):
        if not current:
            return None
        q = str(query).strip().lower()
        if q in current.officer_name.lower() or q in current.role.lower() or q in current.jurisdiction.lower():
            return current
        left_res = self._find_node(current.left, query)
        if left_res:
            return left_res
        return self._find_node(current.right, query)

    def get_all_officers(self):
        """Returns a list of all authority records (role, officer_name, jurisdiction) in the hierarchy."""
        result = []
        def _walk(n):
            if n:
                result.append((n.role, n.officer_name, n.jurisdiction))
                _walk(n.left)
                _walk(n.right)
        _walk(self.root)
        return result

    def print_tree_structure(self, node=None, prefix="", is_left=True):
        """Visual ASCII representation of the resource allocation hierarchy."""
        if node is None:
            node = self.root
        if node is None:
            print("   [Resource Authority Tree is Empty]")
            return

        if node.right:
            self.print_tree_structure(node.right, prefix + ("|   " if is_left else "    "), False)

        print(prefix + ("+-- (L) " if is_left else "+-- (R) ") + str(node))

        if node.left:
            self.print_tree_structure(node.left, prefix + ("    " if is_left else "|   "), True)


# ==============================================================================
# TOPIC 3: BINARY SEARCH TREE (BST) FOR RESOURCE INVENTORY CATALOG
# ==============================================================================
class ResourceBSTNode:
    """Node in Binary Search Tree keyed by numeric Resource ID for O(log n) lookups."""
    def __init__(self, resource_id, item_name, category, total_stock, available_stock, warehouse_bay):
        self.resource_id = resource_id            # Integer Search Key (e.g. 110, 120, 150, 180)
        self.item_name = item_name                # Name of resource commodity
        self.category = category                  # Resource category
        self.total_stock = total_stock            # Total inventory capacity
        self.available_stock = available_stock    # Open / unallocated units
        self.warehouse_bay = warehouse_bay        # Physical warehouse storage sector
        self.left = None
        self.right = None

    def __str__(self):
        return (f"ID: {self.resource_id:<4} | Name: {self.item_name:<28} | "
                f"Cat: {self.category:<14} | Total: {self.total_stock:<5} | "
                f"Avail: {self.available_stock:<5} | Bay: {self.warehouse_bay}")


class ResourceCatalogBST:
    """
    Binary Search Tree storing the master catalog of emergency resources.
    Guarantees:
      - Left subtree Resource IDs < Node Resource ID
      - Right subtree Resource IDs > Node Resource ID
    Average Time Complexity: Search O(log n), Insert O(log n)
    Synchronized with Phase 1 Linked List inventory.
    """
    def __init__(self):
        self.root = None

    @staticmethod
    def _parse_id(resource_id):
        """Converts strings like 'RES-101' or numbers into integer keys for BST."""
        if isinstance(resource_id, int):
            return resource_id
        digits = re.findall(r'\d+', str(resource_id))
        if digits:
            return int(digits[0])
        try:
            return int(resource_id)
        except ValueError:
            return hash(str(resource_id)) % 10000

    def insert(self, resource_id, item_name, category, total_stock, available_stock, warehouse_bay):
        """Inserts a new resource record into the BST."""
        num_id = self._parse_id(resource_id)
        new_node = ResourceBSTNode(num_id, item_name, category, int(total_stock), int(available_stock), warehouse_bay)
        if self.root is None:
            self.root = new_node
            return True

        current = self.root
        while True:
            if num_id < current.resource_id:
                if current.left is None:
                    current.left = new_node
                    return True
                current = current.left
            elif num_id > current.resource_id:
                if current.right is None:
                    current.right = new_node
                    return True
                current = current.right
            else:
                # Duplicate ID detected; update existing stock record
                current.item_name = item_name
                current.category = category
                current.total_stock = int(total_stock)
                current.available_stock = int(available_stock)
                current.warehouse_bay = warehouse_bay
                return False

    def search(self, resource_id):
        """
        Searches for a resource by numeric or string ID using BST binary partitioning.
        Returns: (ResourceBSTNode, comparison_count)
        Time Complexity: Average O(log n), Worst O(n)
        """
        num_id = self._parse_id(resource_id)
        current = self.root
        comparisons = 0
        while current:
            comparisons += 1
            if num_id == current.resource_id:
                return current, comparisons
            elif num_id < current.resource_id:
                current = current.left
            else:
                current = current.right
        return None, comparisons

    def update_stock(self, resource_id, diff_available, diff_total=0):
        """
        CRITICAL LINK: Keeps BST catalog synchronized with Linked List allocations and undos.
        Updates available_stock by diff_available (e.g. -40 upon allocation, +40 upon undo).
        """
        node, _ = self.search(resource_id)
        if node:
            node.available_stock += int(diff_available)
            node.total_stock += int(diff_total)
            return True, node
        return False, None

    def sync_from_linked_list(self, manifest):
        """
        CRITICAL LINK: Populates and syncs the entire BST catalog from the
        Phase 1 Linked List inventory manifest.
        """
        count = 0
        cur = manifest.head if hasattr(manifest, 'head') else None
        while cur:
            rec = cur.data
            r_id = rec.get("id_num") or rec.get("resource_id")
            self.insert(
                r_id,
                rec.get("name", "Unknown Resource"),
                rec.get("category", "General"),
                rec.get("total_units", 0),
                rec.get("available_units", 0),
                rec.get("warehouse_bay", "Bay-Main")
            )
            count += 1
            cur = cur.next
        return count

    def inorder_sorted_display(self, node=None, result=None):
        """
        In-order traversal yields resource records naturally sorted by Resource ID!
        """
        is_top_call = result is None
        if result is None:
            result = []
            node = self.root

        if node:
            self.inorder_sorted_display(node.left, result)
            result.append(node)
            self.inorder_sorted_display(node.right, result)

        if is_top_call:
            if not result:
                print("   [Resource Catalog BST is Empty]")
                return
            for record in result:
                print(f"   {record}")
        return result


# ==============================================================================
# TOPIC 4 & 5: GRAPH (ADJACENCY LIST) & TRAVERSALS (BFS & DFS)
# ==============================================================================
class ResourceDistributionGraph:
    """
    Graph representation of resource supply routes using an Adjacency List.
    Nodes: Central Resource Depots, Regional Distribution Hubs, Field Allocation Centers.
    Edges: Supply routes with delivery distances in kilometers.
    """
    def __init__(self):
        # Dictionary mapping: node -> list of tuples (neighbor, distance_km)
        self.adj_list = {}

    def add_location(self, name):
        """Adds a vertex (depot/hub/allocation center) to the logistics graph."""
        if name not in self.adj_list:
            self.adj_list[name] = []

    def add_route(self, u, v, distance_km=10, bidirectional=True):
        """Adds a resource delivery pipeline between two locations."""
        self.add_location(u)
        self.add_location(v)
        self.adj_list[u].append((v, distance_km))
        if bidirectional:
            self.adj_list[v].append((u, distance_km))

    def display_network(self):
        """Prints the Adjacency List representing resource distribution connections."""
        if not self.adj_list:
            print("   [Resource Distribution Graph is empty]")
            return

        print("   --- ADJACENCY LIST (RESOURCE DISTRIBUTION NETWORK) ---")
        for location, neighbors in self.adj_list.items():
            connected = ", ".join([f"{dest} ({dist}km)" for dest, dist in neighbors])
            print(f"   [{location}] --> {connected if connected else 'No outgoing routes'}")

    # ==========================================================================
    # Traversal 1: Breadth-First Search (BFS)
    # Real-world meaning: Level-by-level resource dispatch, allocating to closest
    # hubs and allocation centers first (Tier 1 -> Tier 2 -> Tier 3).
    # ==========================================================================
    def bfs(self, start_location):
        """
        Breadth-First Search traversal starting from Central Warehouse.
        Returns: list of visited hubs in BFS order, and level distances.
        Time: O(V + E), Space: O(V)
        """
        if start_location not in self.adj_list:
            return [], {}

        visited = set([start_location])
        queue = deque([start_location])
        bfs_order = []
        hop_levels = {start_location: 0}

        while queue:
            current = queue.popleft()
            bfs_order.append(current)

            for neighbor, _ in self.adj_list.get(current, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    hop_levels[neighbor] = hop_levels[current] + 1
                    queue.append(neighbor)

        return bfs_order, hop_levels

    # ==========================================================================
    # Traversal 2: Depth-First Search (DFS)
    # Real-world meaning: Deep pipeline route reconnaissance verifying supply
    # path continuity to the most distant or isolated delivery center.
    # ==========================================================================
    def dfs(self, start_location):
        """
        Depth-First Search traversal starting from a given location.
        Returns: list of visited nodes in DFS order.
        Time: O(V + E), Space: O(V)
        """
        if start_location not in self.adj_list:
            return []

        visited = set()
        dfs_order = []

        def _dfs_helper(node):
            visited.add(node)
            dfs_order.append(node)
            for neighbor, _ in self.adj_list.get(node, []):
                if neighbor not in visited:
                    _dfs_helper(neighbor)

        _dfs_helper(start_location)
        return dfs_order

    # ==========================================================================
    # Shortest Route Optimization: Dijkstra's Algorithm
    # Real-world meaning: Computes optimal fastest delivery route from Central
    # Warehouse to any requested field allocation center.
    # ==========================================================================
    def find_shortest_route(self, start_location="Central Warehouse", destination="Allocation Center Alpha"):
        """
        CRITICAL LINK: Connects resource allocation requests with the transport graph.
        Finds the shortest distance supply route from origin to destination using Dijkstra.
        Returns: (route_path: list, total_distance_km: int)
        """
        if start_location not in self.adj_list:
            self.add_location(start_location)
        if destination not in self.adj_list:
            # Auto-connect newly added or custom destination with realistic default distance
            self.add_route(start_location, destination, distance_km=25)

        # Priority Queue: (distance, current_node, path)
        pq = [(0, start_location, [start_location])]
        min_dist = {loc: float('inf') for loc in self.adj_list}
        min_dist[start_location] = 0

        while pq:
            dist, current, path = heapq.heappop(pq)

            if current == destination:
                return path, dist

            if dist > min_dist[current]:
                continue

            for neighbor, weight in self.adj_list.get(current, []):
                new_dist = dist + weight
                if new_dist < min_dist[neighbor]:
                    min_dist[neighbor] = new_dist
                    heapq.heappush(pq, (new_dist, neighbor, path + [neighbor]))

        return [start_location, destination], 0


# ==============================================================================
# STANDALONE DEMO FOR PHASE 2
# ==============================================================================
def run_phase2_demo():
    print("\n" + "=" * 75)
    print(" >>> RUNNING PHASE 2: STRUCTURED RESOURCE DATA REPRESENTATION <<<")
    print("=" * 75)

    # 1. Binary Tree (Resource Allocation Authority)
    print("\n[1] Constructing Resource Allocation Hierarchy (Binary Tree)...")
    authority_tree = ResourceAllocationTree()
    authority_tree.build_sample_hierarchy()
    print("   Visual Resource Authority Tree:")
    authority_tree.print_tree_structure()

    print("\n[2] Performing Binary Tree Traversals:")
    print("   * PREORDER (Top-down Allocation Quota Directives):")
    for step, item in enumerate(authority_tree.preorder_traversal(authority_tree.root), 1):
        print(f"     Step {step}: {item}")

    print("\n   * INORDER (Symmetrical Sector Stock Auditing):")
    for step, item in enumerate(authority_tree.inorder_traversal(authority_tree.root), 1):
        print(f"     Step {step}: {item}")

    print("\n   * POSTORDER (Bottom-up Replenishment & Clearance Verification):")
    for step, item in enumerate(authority_tree.postorder_traversal(authority_tree.root), 1):
        print(f"     Step {step}: {item}")

    # Authority mapping link demo
    dest = "Allocation Center Alpha"
    officer = authority_tree.get_authority_for_destination(dest)
    print(f"\n   [*] LINKAGE: Allocation Authority for '{dest}':")
    print(f"       Approving Officer: {officer}")

    # 2. Binary Search Tree (Resource Inventory Catalog)
    print("\n[3] Binary Search Tree (BST) for O(log n) Resource Catalog Lookups...")
    catalog_bst = ResourceCatalogBST()
    try:
        from phase1_linear import SAMPLE_RESOURCE_DATASET
        resources_to_insert = [
            (
                r.get("id_num", int(re.search(r'\d+', r["resource_id"]).group(0)) if re.search(r'\d+', r["resource_id"]) else 100),
                r["name"],
                r.get("category", "General Supply"),
                r["total_units"],
                r["available_units"],
                r.get("warehouse_bay", "Bay-Main")
            )
            for r in SAMPLE_RESOURCE_DATASET
        ]
    except Exception:
        resources_to_insert = [
            (101, "Food kits", "Nutrition", 2200, 2200, "Bay-A"),
            (102, "Blankets", "Logistics & Warmth", 3100, 3100, "Bay-B"),
            (103, "Drinking Water", "Hydration", 2800, 2800, "Bay-C"),
            (104, "Medical kits", "Medical", 6900, 6900, "Bay-D"),
            (105, "Clothes", "Logistics & Warmth", 3200, 3200, "Bay-E")
        ]
    for r_id, r_name, cat, tot, avail, bay in resources_to_insert:
        catalog_bst.insert(r_id, r_name, cat, tot, avail, bay)

    print("   * In-order Display (Resources sorted by Resource ID):")
    catalog_bst.inorder_sorted_display()

    print("\n[4] Performing BST Search vs Linear Search Concept:")
    search_id = 103
    result_node, comps = catalog_bst.search(search_id)
    if result_node:
        print(f"   [FOUND in BST] {result_node}")
        print(f"   Comparisons in BST: {comps} (O(log n) efficiency vs linear scan)")

    # Stock update link demo
    print(f"\n   [*] LINKAGE: Updating live stock upon queue allocation (subtracting 40 units of ID 103):")
    catalog_bst.update_stock(103, -40)
    updated_node, _ = catalog_bst.search(103)
    print(f"       Updated BST Node: {updated_node}")

    # 3. Graph Representation & Traversals
    print("\n[5] Resource Distribution Logistics Network (Graph using Adjacency List)...")
    logistics = ResourceDistributionGraph()
    logistics.add_route("Central Warehouse", "North Sector Depot", 15)
    logistics.add_route("Central Warehouse", "South Sector Depot", 20)
    logistics.add_route("North Sector Depot", "Allocation Center Alpha", 8)
    logistics.add_route("North Sector Depot", "Allocation Center Beta", 12)
    logistics.add_route("South Sector Depot", "Allocation Center Gamma", 14)
    logistics.add_route("South Sector Depot", "Allocation Center Delta", 18)
    logistics.add_route("Allocation Center Beta", "Air Freight Logistics Base", 6)
    logistics.add_route("Allocation Center Delta", "Air Freight Logistics Base", 10)
    logistics.display_network()

    print("\n[6] Graph Traversal 1: Breadth-First Search (BFS) [Level-by-Level Dispatch]:")
    bfs_seq, levels = logistics.bfs("Central Warehouse")
    print(f"   BFS Order from 'Central Warehouse': {' -> '.join(bfs_seq)}")
    print("   Delivery Distance (Hops from Origin):")
    for loc, level in levels.items():
        print(f"     * {loc:<28} : Tier {level} Allocation Zone")

    print("\n[7] Graph Traversal 2: Depth-First Search (DFS) [Deep Route Reconnaissance]:")
    dfs_seq = logistics.dfs("Central Warehouse")
    print(f"   DFS Order from 'Central Warehouse': {' -> '.join(dfs_seq)}")

    # Shortest Route Link Demo
    print("\n[8] LINKAGE: Dispatch Route Calculation for Allocation to 'Allocation Center Alpha':")
    route, dist = logistics.find_shortest_route("Central Warehouse", "Allocation Center Alpha")
    print(f"    Optimal Delivery Pipeline: {' -> '.join(route)}")
    print(f"    Total Route Distance: {dist} km")
    print("\n" + "=" * 75)


if __name__ == "__main__":
    run_phase2_demo()
