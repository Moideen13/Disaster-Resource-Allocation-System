"""
================================================================================
DISASTER RESOURCE ALLOCATION SYSTEM (DRAS)
PHASE 1: Core Data Handling using Linear Structures (CLO1)
================================================================================
Syllabus Topics Implemented:
1. Defining dataset input (list of values or simple resource records)
2. Implementing linked list for resource data storage (insert, delete, search, display)
3. Implementing stack and queue for resource allocation (Request Queue & Audit Stack)
4. Applying stack for simple expression handling (infix to postfix & postfix evaluation)
5. Understanding basic efficiency concepts (iterative vs recursive resource stock summation)
================================================================================
"""

import time


# ==============================================================================
# TOPIC 1: DEFINING DATASET INPUT (Simple Resource Records / List of Dictionaries)
# ==============================================================================
# Active resource stock batches managed across the emergency supply network.
SAMPLE_RESOURCE_DATASET = []



# ==============================================================================
# TOPIC 2: IMPLEMENTING LINKED LIST FOR DATA STORAGE (Basic Operations)
# ==============================================================================
class ResourceNode:
    """Node structure for a Singly Linked List representing a resource stock entry."""
    def __init__(self, data):
        self.data = data      # Dictionary containing resource batch attributes
        self.next = None      # Pointer to next resource node


class ResourceManifestLinkedList:
    """
    Singly Linked List implementation for storing and managing active resource inventory.
    Supports: insert_at_beginning, insert_at_end, delete_by_id, search, allocate_stock,
              restore_stock, and display.
    """
    def __init__(self):
        self.head = None
        self.size = 0

    def insert_at_beginning(self, record):
        """
        Inserts a new priority resource batch at the head of the list.
        Time Complexity: O(1)
        """
        new_node = ResourceNode(record)
        new_node.next = self.head
        self.head = new_node
        self.size += 1
        return True

    def insert_at_end(self, record):
        """
        Inserts a new standard resource batch at the tail of the list.
        Time Complexity: O(n)
        """
        new_node = ResourceNode(record)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self.size += 1
        return True

    def find_by_id(self, resource_id):
        """
        Searches for a resource node by resource_id or id_num.
        Time: O(n), Space: O(1)
        """
        if not resource_id or self.head is None:
            return None
        target = str(resource_id).strip().lower()
        current = self.head
        while current:
            cur_rid = str(current.data.get("resource_id", "")).lower()
            cur_num = str(current.data.get("id_num", "")).lower()
            if cur_rid == target or cur_num == target:
                return current
            current = current.next
        return None

    def upsert(self, record, at_head=False):
        """
        Upsert operation: if resource_id exists, increments available/total units in-place.
        Otherwise, inserts a new node.
        Time: O(n), Space: O(1)
        """
        rid = record.get("resource_id")
        existing = self.find_by_id(rid)
        if existing:
            incoming_avail = record.get("available_units", 0)
            incoming_total = record.get("total_units", incoming_avail)
            existing.data["available_units"] = existing.data.get("available_units", 0) + incoming_avail
            existing.data["total_units"] = existing.data.get("total_units", 0) + incoming_total
            return "UPDATED", existing.data
        else:
            if at_head:
                self.insert_at_beginning(record)
            else:
                self.insert_at_end(record)
            return "INSERTED", record

    def delete_by_id(self, resource_id):
        """
        Deletes a resource record matching resource_id (e.g. when decommissioned or depleted).
        Time: O(n), Space: O(1)
        """
        if self.head is None:
            return None

        rid_target = str(resource_id).strip().lower()

        # If head is the target node
        if (str(self.head.data.get("resource_id", "")).lower() == rid_target or
                str(self.head.data.get("id_num", "")).lower() == rid_target):
            deleted_record = self.head.data
            self.head = self.head.next
            self.size -= 1
            return deleted_record

        # Search for target node
        current = self.head
        while current.next:
            cur_rid = str(current.next.data.get("resource_id", "")).lower()
            cur_num = str(current.next.data.get("id_num", "")).lower()
            if cur_rid == rid_target or cur_num == rid_target:
                break
            current = current.next

        if current.next is None:
            return None  # Not found

        deleted_record = current.next.data
        current.next = current.next.next
        self.size -= 1
        return deleted_record

    def search(self, resource_id):
        """
        Searches linearly for a resource matching resource_id (either string or numeric ID).
        Time: O(n), Space: O(1)
        """
        current = self.head
        position = 0
        target = str(resource_id).strip().lower()
        while current:
            cur_rid = str(current.data.get("resource_id", "")).lower()
            cur_num = str(current.data.get("id_num", "")).lower()
            if cur_rid == target or cur_num == target:
                return current.data, position
            current = current.next
            position += 1
        return None, -1

    def allocate_stock(self, resource_id, quantity):
        """
        CRITICAL LINK: Dequeuing a request deducts stock from this Linked List manifest.
        Validates available units and updates available_units and allocated_units.
        Returns: (success: bool, info_dict_or_error_msg)
        """
        record, pos = self.search(resource_id)
        if not record:
            return False, f"Resource '{resource_id}' not found in inventory."

        avail = record.get("available_units", 0)
        qty = int(quantity)
        if avail < qty:
            return False, (f"Insufficient stock for {record.get('name')}: "
                          f"Requested {qty} units, but only {avail} available in Linked List.")

        old_avail = record["available_units"]
        record["available_units"] -= qty
        record["allocated_units"] = record.get("allocated_units", 0) + qty

        return True, {
            "record": record,
            "resource_id": record.get("resource_id"),
            "name": record.get("name"),
            "allocated_quantity": qty,
            "old_available": old_avail,
            "new_available": record["available_units"],
            "total_allocated": record["allocated_units"]
        }

    def restore_stock(self, resource_id, quantity):
        """
        CRITICAL LINK: Popping from the LIFO Stack (Undo) restores stock back to Linked List.
        Reverses the deduction of allocated stock.
        """
        record, pos = self.search(resource_id)
        if not record:
            return False, f"Resource '{resource_id}' not found in inventory."

        qty = int(quantity)
        old_avail = record.get("available_units", 0)
        record["available_units"] = old_avail + qty
        record["allocated_units"] = max(0, record.get("allocated_units", 0) - qty)

        return True, {
            "record": record,
            "resource_id": record.get("resource_id"),
            "name": record.get("name"),
            "restored_quantity": qty,
            "old_available": old_avail,
            "new_available": record["available_units"]
        }

    def to_list(self):
        """Returns all records in the linked list as a Python list."""
        items = []
        cur = self.head
        while cur:
            items.append(cur.data)
            cur = cur.next
        return items

    def display(self):
        """Prints all resource records in the linked list sequentially."""
        if self.head is None:
            print("   [Resource Linked List is Empty]")
            return

        current = self.head
        idx = 1
        while current:
            rec = current.data
            print(f"   [{idx}] ID: {rec.get('resource_id')} | Name: {rec.get('name'):<27} | "
                  f"Cat: {rec.get('category'):<15} | Avail: {rec.get('available_units'):<5} | "
                  f"Alloc: {rec.get('allocated_units'):<5} | Total: {rec.get('total_units'):<5} | "
                  f"Bay: {rec.get('warehouse_bay', 'N/A')}")
            current = current.next
            idx += 1


# ==============================================================================
# STRUCTURED MODELS: RESOURCE REQUEST & ALLOCATION ACTION
# ==============================================================================
class ResourceRequest:
    """
    Represents an inbound resource allocation request waiting in the FIFO Queue.
    Explicitly links to a specific resource batch stored in the Linked List inventory.
    """
    def __init__(self, request_id, resource_id, quantity, destination, officer="Field Officer", urgency="High"):
        self.request_id = str(request_id)
        self.resource_id = str(resource_id)
        self.quantity = int(quantity)
        self.destination = destination
        self.officer = officer
        self.urgency = urgency

    def __str__(self):
        return (f"[{self.request_id}] {self.destination} requested {self.quantity} units of "
                f"{self.resource_id} (Urgency: {self.urgency} | Officer: {self.officer})")

    def to_dict(self):
        return {
            "request_id": self.request_id,
            "resource_id": self.resource_id,
            "quantity": self.quantity,
            "destination": self.destination,
            "officer": self.officer,
            "urgency": self.urgency
        }


class AllocationAction:
    """
    Represents an executed resource allocation logged in the LIFO Action Stack.
    Retains all attributes needed to immediately reverse/undo the transaction if needed.
    """
    def __init__(self, action_id, request_id, resource_id, resource_name, quantity,
                 destination, route=None, distance_km=0, officer="HQ Command", prev_avail=0):
        self.action_id = str(action_id)
        self.request_id = str(request_id)
        self.resource_id = str(resource_id)
        self.resource_name = resource_name
        self.quantity = int(quantity)
        self.destination = destination
        self.route = route or []
        self.distance_km = distance_km
        self.officer = officer
        self.prev_avail = prev_avail
        self.timestamp = time.strftime("%H:%M:%S")

    def __str__(self):
        route_str = " -> ".join(self.route) if self.route else "Direct Dispatch"
        return (f"[{self.action_id} @ {self.timestamp}] ALLOCATED {self.quantity} units of "
                f"{self.resource_name} ({self.resource_id}) to {self.destination} | "
                f"Route: {route_str} ({self.distance_km}km) | Approved: {self.officer}")


# ==============================================================================
# TOPIC 3: IMPLEMENTING STACK AND QUEUE FOR RESOURCE ALLOCATION
# ==============================================================================
class Stack:
    """
    LIFO (Last-In-First-Out) Stack implementation.
    Used for the Resource Allocation Audit Log & Undo / Rollback mechanism.
    """
    def __init__(self):
        self._items = []

    def push(self, item):
        """Pushes an allocation transaction onto the top of the stack. Time: O(1)"""
        self._items.append(item)

    def pop(self):
        """Removes and returns most recent allocation action from stack. Time: O(1)"""
        if self.is_empty():
            return None
        return self._items.pop()

    def peek(self):
        """Returns the most recent allocation action without removing it. Time: O(1)"""
        if self.is_empty():
            return None
        return self._items[-1]

    def is_empty(self):
        """Checks if stack contains zero elements."""
        return len(self._items) == 0

    def size(self):
        """Returns current number of logged allocation actions."""
        return len(self._items)

    def get_items(self):
        """Returns internal list copy."""
        return list(self._items)

    def display(self):
        """Displays stack contents from top to bottom."""
        if self.is_empty():
            print("   [Allocation Audit Stack is Empty]")
            return
        print("   --- TOP OF STACK (Most Recent Allocation Action) ---")
        for i in range(len(self._items) - 1, -1, -1):
            print(f"   [{i + 1}] {self._items[i]}")
        print("   --- BOTTOM OF STACK ---")


class Queue:
    """
    FIFO (First-In-First-Out) Queue implementation.
    Used for the Inbound Resource Request Dispatch Pipeline.
    Incoming requests for resources wait in line to be allocated.
    """
    def __init__(self):
        self._items = []

    def enqueue(self, item):
        """Appends a new resource request to the rear of the queue. Time: O(1)"""
        self._items.append(item)

    def dequeue(self):
        """Removes and returns oldest pending resource request from front. Time: O(n)"""
        if self.is_empty():
            return None
        return self._items.pop(0)

    def peek(self):
        """Returns front resource request without removing it. Time: O(1)"""
        if self.is_empty():
            return None
        return self._items[0]

    def is_empty(self):
        """Checks if queue contains zero pending requests."""
        return len(self._items) == 0

    def size(self):
        """Returns current number of pending requests."""
        return len(self._items)

    def get_items(self):
        """Returns internal list copy."""
        return list(self._items)

    def display(self):
        """Displays resource requests from front to rear."""
        if self.is_empty():
            print("   [Resource Request Queue is Empty]")
            return
        print("   --- FRONT OF QUEUE (Next Request to be Allocated) ---")
        for i, item in enumerate(self._items):
            print(f"   Position #{i + 1}: {item}")
        print("   --- REAR OF QUEUE ---")


# ==============================================================================
# TOPIC 4: APPLYING STACK FOR EXPRESSION HANDLING (Infix to Postfix & Evaluation)
# ==============================================================================
class ResourceFormulaEvaluator:
    """
    Demonstrates Stack application for arithmetic expression handling.
    In Resource Allocation, logistics officers calculate dynamic supply demand:
    Formula 1 (Demand Ratio): ( R / A ) * 100
      Where:
        R = Requested Quantity (e.g. 120 units)
        A = Available Stock in inventory (e.g. 255 units)
    Formula 2 (Urgency Priority Score): ( U * 20 ) + ( ( R / A ) * 50 )
      Where:
        U = Urgency / Criticality Level (1 to 5)
        R = Requested Quantity
        A = Available Stock
    """

    OPERATOR_PRECEDENCE = {
        '+': 1,
        '-': 1,
        '*': 2,
        '/': 2,
        '^': 3
    }

    @staticmethod
    def is_operator(token):
        return token in ResourceFormulaEvaluator.OPERATOR_PRECEDENCE

    @staticmethod
    def infix_to_postfix(infix_expression):
        """
        Converts an infix expression string into postfix (Reverse Polish Notation)
        using the custom Stack data structure (Shunting Yard algorithm).
        """
        operator_stack = Stack()
        postfix_tokens = []
        raw_tokens = infix_expression.replace('(', ' ( ').replace(')', ' ) ').split()

        for token in raw_tokens:
            if token.isalnum():  # Operand: number or variable name (e.g. 100, B, U)
                postfix_tokens.append(token)
            elif token == '(':
                operator_stack.push(token)
            elif token == ')':
                while not operator_stack.is_empty() and operator_stack.peek() != '(':
                    postfix_tokens.append(operator_stack.pop())
                if not operator_stack.is_empty() and operator_stack.peek() == '(':
                    operator_stack.pop()  # Discard '('
            elif ResourceFormulaEvaluator.is_operator(token):
                curr_prec = ResourceFormulaEvaluator.OPERATOR_PRECEDENCE[token]
                while (not operator_stack.is_empty() and
                       operator_stack.peek() != '(' and
                       ResourceFormulaEvaluator.OPERATOR_PRECEDENCE.get(operator_stack.peek(), 0) >= curr_prec):
                    postfix_tokens.append(operator_stack.pop())
                operator_stack.push(token)

        while not operator_stack.is_empty():
            postfix_tokens.append(operator_stack.pop())

        return " ".join(postfix_tokens)

    @staticmethod
    def evaluate_postfix(postfix_expression, variables=None):
        """
        Evaluates a postfix expression using Stack.
        Replaces variable symbols with given dictionary values (e.g., {'B': 450, 'U': 40}).
        """
        if variables is None:
            variables = {}

        operand_stack = Stack()
        tokens = postfix_expression.split()

        for token in tokens:
            if token in variables:
                operand_stack.push(float(variables[token]))
            elif token.replace('.', '', 1).isdigit():
                operand_stack.push(float(token))
            elif ResourceFormulaEvaluator.is_operator(token):
                val2 = operand_stack.pop()
                val1 = operand_stack.pop()
                if val1 is None or val2 is None:
                    raise ValueError(f"Malformed postfix expression near operator '{token}'")

                if token == '+':
                    operand_stack.push(val1 + val2)
                elif token == '-':
                    operand_stack.push(val1 - val2)
                elif token == '*':
                    operand_stack.push(val1 * val2)
                elif token == '/':
                    if val2 == 0:
                        raise ZeroDivisionError("Cannot divide by zero in resource demand calculation.")
                    operand_stack.push(val1 / val2)
                elif token == '^':
                    operand_stack.push(val1 ** val2)

        return operand_stack.pop()


# ==============================================================================
# TOPIC 5: UNDERSTANDING BASIC EFFICIENCY CONCEPTS (Iterative vs Recursive)
# ==============================================================================
class EfficiencyBenchmark:
    """
    Demonstrates efficiency comparison between iterative and recursive solutions
    applied to calculating total available resource stock across our Linked List.
    """

    @staticmethod
    def sum_resources_iterative(head_node):
        """
        Iterative approach to sum available resource units.
        Time Complexity: O(n)
        Auxiliary Space: O(1)
        """
        total = 0
        step_count = 0
        current = head_node
        while current:
            step_count += 1
            total += current.data.get("available_units", 0)
            current = current.next
        return total, step_count

    @staticmethod
    def sum_resources_recursive(node, depth=1):
        """
        Recursive approach to sum available resource units.
        Time Complexity: O(n)
        Auxiliary Space: O(n) due to call stack frames.
        """
        if node is None:
            return 0, 0

        sub_total, max_depth = EfficiencyBenchmark.sum_resources_recursive(node.next, depth + 1)
        current_units = node.data.get("available_units", 0)
        return current_units + sub_total, max(depth, max_depth)


# ==============================================================================
# STANDALONE DEMO FOR PHASE 1
# ==============================================================================
def run_phase1_demo():
    print("\n" + "=" * 75)
    print(" >>> RUNNING PHASE 1: CORE RESOURCE DATA HANDLING (LINEAR STRUCTURES) <<<")
    print("=" * 75)

    # 1. Dataset Initialization & Linked List Storage
    print("\n[1] Storing Initial Resource Dataset in Singly Linked List...")
    manifest = ResourceManifestLinkedList()
    for rec in SAMPLE_RESOURCE_DATASET:
        manifest.insert_at_end(rec)
    manifest.display()

    # Search demo
    print("\n[2] Searching for Resource 'RES-103' in Linked List...")
    found, pos = manifest.search("RES-103")
    if found:
        print(f"   Found '{found['name']}' at position index {pos} with available stock: {found['available_units']}.")

    # Deletion demo
    print("\n[3] Deleting Resource 'RES-105' from Linked List...")
    deleted = manifest.delete_by_id("RES-105")
    if deleted:
        print(f"   Deleted Resource: {deleted['name']} (ID: {deleted['resource_id']})")
    print("   Updated Resource Linked List:")
    manifest.display()

    # 2. Queue (Resource Requests) & Live Stock Allocation Linkage
    print("\n[4] Interconnected Pipeline: FIFO Queue Dequeue -> Linked List Stock Deduction -> Stack Log...")
    req_queue = Queue()
    req_queue.enqueue(ResourceRequest("REQ-101", "RES-103", 40, "Field Clinic Alpha", "Maj. Arun", "High"))
    req_queue.enqueue(ResourceRequest("REQ-102", "RES-101", 100, "Community Base Beta", "Capt. Neha", "Critical"))
    req_queue.enqueue(ResourceRequest("REQ-103", "RES-102", 150, "Emergency Ward Gamma", "Capt. Vikram", "High"))
    req_queue.display()

    print("\n   [*] Dequeuing Front Request & Allocating from Linked List Manifest:")
    served_req = req_queue.dequeue()
    print(f"       Serving: {served_req}")

    # LINKAGE: Deduct from Linked List
    ok, alloc_info = manifest.allocate_stock(served_req.resource_id, served_req.quantity)
    action_stack = Stack()
    if ok:
        print(f"       [>>> ALLOCATED] Successfully allocated {alloc_info['allocated_quantity']} units of {alloc_info['name']}!")
        print(f"       Linked List Stock Updated: Available {alloc_info['old_available']} -> {alloc_info['new_available']} units.")

        # LINKAGE: Push to Action Stack
        action_item = AllocationAction(
            action_id="ACT-101",
            request_id=served_req.request_id,
            resource_id=served_req.resource_id,
            resource_name=alloc_info['name'],
            quantity=served_req.quantity,
            destination=served_req.destination,
            route=["Central Warehouse", "North Sector Depot", served_req.destination],
            distance_km=23,
            officer=served_req.officer,
            prev_avail=alloc_info['old_available']
        )
        action_stack.push(action_item)
        print(f"       [+] Logged Allocation Transaction to LIFO Audit Stack.")

    print(f"\n   Remaining pending requests in Queue: {req_queue.size()}")

    # 3. Stack (Resource Allocation Audit Log & Undo / Rollback Linkage)
    print("\n[5] LIFO Stack Audit Trail & Undo Demonstration (Reversing Stock Deduction)...")
    action_stack.push(AllocationAction("ACT-102", "REQ-102", "RES-101", "Clean Potable Water", 100, "Community Base Beta", ["Central Warehouse", "North Sector Depot", "Community Base Beta"], 27, "Capt. Neha", 420))
    action_stack.display()

    print("\n   [*] Executing UNDO / Rollback on Most Recent Allocation (Pop Stack):")
    undone = action_stack.pop()
    print(f"       Popped Transaction: {undone}")
    if isinstance(undone, AllocationAction):
        # LINKAGE: Restore stock back to Linked List
        ok, restore_info = manifest.restore_stock(undone.resource_id, undone.quantity)
        if ok:
            print(f"       [<<< ROLLBACK COMPLETE] Restored {undone.quantity} units of {restore_info['name']} to inventory.")
            print(f"       Linked List Stock Restored: Available {restore_info['old_available']} -> {restore_info['new_available']} units.")
    print(f"       Current Top Stack Entry: {action_stack.peek()}")

    # 4. Infix to Postfix & Postfix Evaluation (Stack Application)
    print("\n[6] Stack Application: Dynamic Resource Demand & Priority Formulas...")
    # Formula 1: Demand Ratio ( R / A ) * 100
    formula_1 = "( R / A ) * 100"
    postfix_1 = ResourceFormulaEvaluator.infix_to_postfix(formula_1)
    vars_demand_1 = {"R": 120, "A": 255}
    result_1 = ResourceFormulaEvaluator.evaluate_postfix(postfix_1, vars_demand_1)
    print(f"   Formula 1 (Demand Ratio)       : {formula_1}")
    print(f"   Converted Postfix              : {postfix_1}")
    print(f"   Variables                      : R = {vars_demand_1['R']} (Requested), A = {vars_demand_1['A']} (Available)")
    print(f"   Calculated Demand Percentage   : {result_1:.1f}% Demand Ratio")

    # Formula 2: Urgency Priority Score ( U * 20 ) + ( ( R / A ) * 50 )
    formula_2 = "( U * 20 ) + ( ( R / A ) * 50 )"
    postfix_2 = ResourceFormulaEvaluator.infix_to_postfix(formula_2)
    vars_demand_2 = {"U": 4, "R": 120, "A": 255}
    result_2 = ResourceFormulaEvaluator.evaluate_postfix(postfix_2, vars_demand_2)
    print(f"\n   Formula 2 (Urgency Priority)   : {formula_2}")
    print(f"   Converted Postfix              : {postfix_2}")
    print(f"   Variables                      : U = {vars_demand_2['U']} (Urgency 1-5), R = {vars_demand_2['R']}, A = {vars_demand_2['A']}")
    print(f"   Calculated Priority Score      : {result_2:.1f} Priority Points")

    # 5. Efficiency Concept: Iterative vs Recursive
    print("\n[7] Efficiency Comparison: Iterative vs Recursive Resource Summation...")
    iter_sum, iter_steps = EfficiencyBenchmark.sum_resources_iterative(manifest.head)
    rec_sum, rec_depth = EfficiencyBenchmark.sum_resources_recursive(manifest.head)

    print(f"   Iterative Result : Total Available Units = {iter_sum} | Loop Steps = {iter_steps} | Space: O(1)")
    print(f"   Recursive Result : Total Available Units = {rec_sum} | Call Stack Depth = {rec_depth} | Space: O(n)")
    print("   Analysis: Both achieve O(n) time, but the iterative approach is superior in production")
    print("             because it uses O(1) auxiliary memory, avoiding recursion stack overflow.")
    print("\n" + "=" * 75)


if __name__ == "__main__":
    run_phase1_demo()
