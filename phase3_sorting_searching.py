"""
================================================================================
DISASTER RESOURCE ALLOCATION SYSTEM (DRAS)
PHASE 3: Data Processing using Searching and Sorting (CLO3)
================================================================================
Syllabus Topics Implemented:
1. Implementing linear search and binary search on dataset
2. Applying sorting techniques (Merge Sort, Quick Sort, Insertion Sort)
3. Using sorting and searching as part of data analysis workflow
4. Introducing heap or priority-based processing (basic usage only)
================================================================================
"""

import time
import copy


# ==============================================================================
# SAMPLE DISASTER RESOURCE DATASET (Raw Inventory Records)
# ==============================================================================
URGENCY_MAP = {"Critical": 4, "High": 3, "Medium": 2, "Low": 1}

try:
    from phase1_linear import SAMPLE_RESOURCE_DATASET
    SAMPLE_DISASTER_RESOURCES = [
        {
            **r,
            "urgency_score": URGENCY_MAP.get(r.get("urgency", "Medium"), 2)
        }
        for r in SAMPLE_RESOURCE_DATASET
    ]
except Exception:
    SAMPLE_DISASTER_RESOURCES = [
        {
            "resource_id": "RES-101",
            "id_num": 101,
            "name": "Food kits",
            "category": "Nutrition",
            "total_units": 2200,
            "allocated_units": 0,
            "available_units": 2200,
            "unit_type": "Kits",
            "urgency": "Critical",
            "urgency_score": 4,
            "warehouse_bay": "Bay-A"
        },
        {
            "resource_id": "RES-102",
            "id_num": 102,
            "name": "Blankets",
            "category": "Logistics & Warmth",
            "total_units": 3100,
            "allocated_units": 0,
            "available_units": 3100,
            "unit_type": "Bundles",
            "urgency": "High",
            "urgency_score": 3,
            "warehouse_bay": "Bay-B"
        },
        {
            "resource_id": "RES-103",
            "id_num": 103,
            "name": "Drinking Water",
            "category": "Hydration",
            "total_units": 2800,
            "allocated_units": 0,
            "available_units": 2800,
            "unit_type": "Crates",
            "urgency": "Critical",
            "urgency_score": 4,
            "warehouse_bay": "Bay-C"
        },
        {
            "resource_id": "RES-104",
            "id_num": 104,
            "name": "Medical kits",
            "category": "Medical",
            "total_units": 6900,
            "allocated_units": 0,
            "available_units": 6900,
            "unit_type": "Kits",
            "urgency": "Critical",
            "urgency_score": 4,
            "warehouse_bay": "Bay-D"
        },
        {
            "resource_id": "RES-105",
            "id_num": 105,
            "name": "Clothes",
            "category": "Logistics & Warmth",
            "total_units": 3200,
            "allocated_units": 0,
            "available_units": 3200,
            "unit_type": "Bales",
            "urgency": "Medium",
            "urgency_score": 2,
            "warehouse_bay": "Bay-E"
        }
    ]


# ==============================================================================
# TOPIC 1: SEARCHING ALGORITHMS (Linear Search & Binary Search)
# ==============================================================================

class LinearSearchEngine:
    """
    Linear Search Implementation for Disaster Resource Datasets.
    Sequential scanning algorithm: inspects elements one by one from start to end.
    Characteristics:
      - Does NOT require dataset to be sorted.
      - Best Case: O(1) (target is at index 0).
      - Worst Case: O(n) (target is at last index or not present).
      - Average Case: O(n) (target found around middle n/2).
      - Space Complexity: O(1) auxiliary space.
    """

    @staticmethod
    def search_by_id(dataset, target_id):
        """
        Searches linearly by resource_id (string or integer).
        Returns: (record_dict or None, index, comparisons_count)
        """
        comparisons = 0
        target_str = str(target_id).strip().upper()

        for idx, item in enumerate(dataset):
            comparisons += 1
            cur_id = str(item.get("resource_id", "")).strip().upper()
            cur_num = str(item.get("id_num", "")).strip()

            if cur_id == target_str or cur_num == target_str:
                return item, idx, comparisons

        return None, -1, comparisons

    @staticmethod
    def search_by_name(dataset, query_str):
        """
        Searches linearly for emergency resources containing a query keyword.
        Returns: (matching_records_list, comparisons_count)
        """
        comparisons = 0
        matches = []
        q = str(query_str).strip().lower()

        for idx, item in enumerate(dataset):
            comparisons += 1
            if q in item.get("name", "").lower():
                matches.append((idx, item))

        return matches, comparisons

    @staticmethod
    def filter_by_urgency(dataset, urgency_level):
        """
        Scans dataset and filters resources by urgency rating ('Critical', 'High', etc.).
        Time: O(n)
        """
        comparisons = 0
        matches = []
        target = str(urgency_level).strip().lower()

        for idx, item in enumerate(dataset):
            comparisons += 1
            if item.get("urgency", "").lower() == target:
                matches.append(item)

        return matches, comparisons


class BinarySearchEngine:
    """
    Binary Search Implementation for Disaster Resource Datasets.
    Divide-and-Conquer searching algorithm: repeatedly halves the search space.
    CRITICAL PRECONDITION: The dataset MUST be sorted on the search key!
    Characteristics:
      - Best Case: O(1) (middle element is target).
      - Worst Case: O(log n) (repeated division until size is 1).
      - Average Case: O(log n).
      - Space Complexity: O(1) iterative, O(log n) recursive call stack.
    """

    @staticmethod
    def extract_id_num(val):
        """Converts strings like 'RES-103', 'res-103', '103', or 103 into numeric 103."""
        if val is None:
            return None
        if isinstance(val, int):
            return val
        s = str(val).strip()
        import re
        match = re.search(r'\d+', s)
        if match:
            return int(match.group(0))
        return None

    @staticmethod
    def is_sorted(dataset, key="id_num"):
        """Validates whether dataset is properly sorted by the specified key."""
        for i in range(len(dataset) - 1):
            val_a = dataset[i].get(key)
            val_b = dataset[i + 1].get(key)
            if val_a is not None and val_b is not None and val_a > val_b:
                return False
        return True

    @classmethod
    def binary_search_by_id_iterative(cls, sorted_dataset, target_id_num):
        """
        Iterative Binary Search on a dataset sorted by numeric 'id_num'.
        Accepts numeric IDs (103) as well as prefixed IDs ('RES-103').
        Returns: (record_dict or None, index, comparisons_count, trace_log)
        """
        comparisons = 0
        trace_log = []
        low = 0
        high = len(sorted_dataset) - 1

        target = cls.extract_id_num(target_id_num)
        if target is None:
            return None, -1, 0, [f"Error: Target '{target_id_num}' does not contain a valid Resource ID (e.g. RES-103 or 103)."]

        while low <= high:
            mid = (low + high) // 2
            mid_val = sorted_dataset[mid].get("id_num", 0)
            comparisons += 1

            trace_log.append({
                "iteration": len(trace_log) + 1,
                "low_idx": low,
                "high_idx": high,
                "mid_idx": mid,
                "mid_value": mid_val,
                "mid_name": sorted_dataset[mid].get("name", ""),
                "target": target
            })

            if mid_val == target:
                return sorted_dataset[mid], mid, comparisons, trace_log
            elif mid_val < target:
                low = mid + 1
            else:
                high = mid - 1

        return None, -1, comparisons, trace_log

    @classmethod
    def binary_search_by_id_recursive(cls, sorted_dataset, target_id_num, low=0, high=None, comparisons=0):
        """
        Recursive Binary Search demonstrating the divide-and-conquer recurrence relation:
        T(n) = T(n/2) + O(1) -> O(log n) by Master Theorem.
        """
        target = cls.extract_id_num(target_id_num)
        if target is None:
            return None, -1, comparisons

        if high is None:
            high = len(sorted_dataset) - 1

        if low > high:
            return None, -1, comparisons

        mid = (low + high) // 2
        mid_val = sorted_dataset[mid].get("id_num", 0)
        comparisons += 1

        if mid_val == target:
            return sorted_dataset[mid], mid, comparisons
        elif mid_val < target:
            return cls.binary_search_by_id_recursive(sorted_dataset, target, mid + 1, high, comparisons)
        else:
            return cls.binary_search_by_id_recursive(sorted_dataset, target, low, mid - 1, comparisons)

    @staticmethod
    def binary_search_by_name(sorted_dataset, target_name):
        """
        Binary Search on a dataset sorted alphabetically by commodity 'name'.
        Returns: (record_dict or None, index, comparisons_count, trace_log)
        """
        target = str(target_name).strip().lower()
        low = 0
        high = len(sorted_dataset) - 1
        comparisons = 0
        trace_log = []

        while low <= high:
            mid = (low + high) // 2
            mid_name = sorted_dataset[mid].get("name", "").strip().lower()
            comparisons += 1

            trace_log.append({
                "iteration": len(trace_log) + 1,
                "low_idx": low,
                "high_idx": high,
                "mid_idx": mid,
                "mid_value": sorted_dataset[mid].get("name", ""),
                "target": target_name
            })

            if mid_name == target:
                return sorted_dataset[mid], mid, comparisons, trace_log
            elif mid_name < target:
                low = mid + 1
            else:
                high = mid - 1

        return None, -1, comparisons, trace_log

    @staticmethod
    def binary_search_by_stock(sorted_dataset, target_units):
        """
        Searches a dataset sorted by 'available_units' for an exact stock match
        or returns the nearest bracket.
        """
        low = 0
        high = len(sorted_dataset) - 1
        comparisons = 0

        while low <= high:
            mid = (low + high) // 2
            mid_stock = sorted_dataset[mid].get("available_units", 0)
            comparisons += 1

            if mid_stock == target_units:
                return sorted_dataset[mid], mid, comparisons
            elif mid_stock < target_units:
                low = mid + 1
            else:
                high = mid - 1

        return None, -1, comparisons


# ==============================================================================
# TOPIC 2: SORTING TECHNIQUES (Merge Sort, Quick Sort, Insertion Sort)
# ==============================================================================

class MergeSort:
    """
    Merge Sort: Divide-and-Conquer Sorting Algorithm.
    Logic:
      1. Divide: Split unsorted array into two halves at midpoint.
      2. Conquer: Recursively sort both subarrays.
      3. Combine: Merge the two sorted subarrays into a single sorted list.
    Complexity:
      - Best Case: O(n log n)
      - Worst Case: O(n log n)
      - Average Case: O(n log n)
      - Space: O(n) auxiliary memory (for merge buffers)
      - Stability: STABLE (preserves original order of equal items)
    """

    @classmethod
    def sort(cls, dataset, key_fn=lambda x: x["id_num"], reverse=False, metrics=None):
        """
        Sorts the disaster resource list using Merge Sort.
        Returns a newly sorted list (pure functional, non-destructive).
        """
        if metrics is None:
            metrics = {"splits": 0, "merges": 0, "comparisons": 0}

        if len(dataset) <= 1:
            return dataset

        metrics["splits"] += 1
        mid = len(dataset) // 2
        left_half = cls.sort(dataset[:mid], key_fn, reverse, metrics)
        right_half = cls.sort(dataset[mid:], key_fn, reverse, metrics)

        return cls._merge(left_half, right_half, key_fn, reverse, metrics)

    @staticmethod
    def _merge(left, right, key_fn, reverse, metrics):
        """Merges two sorted subarrays into a single sorted list."""
        merged = []
        i = j = 0

        while i < len(left) and j < len(right):
            metrics["comparisons"] += 1
            val_left = key_fn(left[i])
            val_right = key_fn(right[j])

            condition = (val_left >= val_right) if reverse else (val_left <= val_right)
            if condition:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1

        while i < len(left):
            merged.append(left[i])
            i += 1

        while j < len(right):
            merged.append(right[j])
            j += 1

        metrics["merges"] += 1
        return merged


class QuickSort:
    """
    Quick Sort: In-Place Partitioning Divide-and-Conquer Sorting Algorithm.
    Logic:
      1. Pick a pivot element (e.g. rightmost element).
      2. Partition: Rearrange array so elements smaller than pivot are on left,
         and larger elements are on right.
      3. Recursively apply Quick Sort to left and right partitions.
    Complexity:
      - Best Case: O(n log n) (balanced partitions)
      - Worst Case: O(n^2) (already sorted and poorly chosen pivot)
      - Average Case: O(n log n)
      - Space: O(log n) call stack auxiliary memory
      - Stability: UNSTABLE
    """

    @classmethod
    def sort(cls, dataset, key_fn=lambda x: x["id_num"], reverse=False):
        """
        Wrapper that creates a copy and runs in-place Quick Sort.
        Returns: (sorted_list, metrics_dict)
        """
        data_copy = copy.deepcopy(dataset)
        metrics = {"partitions": 0, "swaps": 0, "comparisons": 0}
        cls._quicksort_helper(data_copy, 0, len(data_copy) - 1, key_fn, reverse, metrics)
        return data_copy, metrics

    @classmethod
    def _quicksort_helper(cls, arr, low, high, key_fn, reverse, metrics):
        if low < high:
            pivot_idx = cls._partition(arr, low, high, key_fn, reverse, metrics)
            cls._quicksort_helper(arr, low, pivot_idx - 1, key_fn, reverse, metrics)
            cls._quicksort_helper(arr, pivot_idx + 1, high, key_fn, reverse, metrics)

    @classmethod
    def _partition(cls, arr, low, high, key_fn, reverse, metrics):
        metrics["partitions"] += 1
        pivot_val = key_fn(arr[high])
        i = low - 1  # Index of smaller element

        for j in range(low, high):
            metrics["comparisons"] += 1
            cur_val = key_fn(arr[j])

            condition = (cur_val >= pivot_val) if reverse else (cur_val <= pivot_val)
            if condition:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                metrics["swaps"] += 1

        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        metrics["swaps"] += 1
        return i + 1


class InsertionSort:
    """
    Insertion Sort: Incremental Comparison Sorting Algorithm.
    Logic:
      Builds final sorted array one element at a time, inserting each element
      into its correct relative position within the already sorted prefix.
    Complexity:
      - Best Case: O(n) (already sorted array, 1 comparison per element)
      - Worst Case: O(n^2) (reverse sorted array)
      - Average Case: O(n^2)
      - Space: O(1) in-place auxiliary memory
      - Stability: STABLE
    Real-world Disaster Fit:
      Ideal for inserting newly arriving relief shipments into an already-sorted depot catalog.
    """

    @staticmethod
    def sort(dataset, key_fn=lambda x: x["available_units"], reverse=False):
        data_copy = copy.deepcopy(dataset)
        comparisons = 0
        shifts = 0

        for i in range(1, len(data_copy)):
            key_item = data_copy[i]
            key_val = key_fn(key_item)
            j = i - 1

            while j >= 0:
                comparisons += 1
                cur_val = key_fn(data_copy[j])
                condition = (cur_val < key_val) if reverse else (cur_val > key_val)

                if condition:
                    data_copy[j + 1] = data_copy[j]
                    shifts += 1
                    j -= 1
                else:
                    break

            data_copy[j + 1] = key_item

        return data_copy, {"comparisons": comparisons, "shifts": shifts}


# ==============================================================================
# TOPIC 3: DATA ANALYSIS WORKFLOW USING SEARCHING & SORTING
# ==============================================================================

class DisasterDataAnalysisWorkflow:
    """
    End-to-End Data Analysis Pipeline for Emergency Logistics Management.
    Workflow Steps:
      1. Ingest raw/unsorted resource manifest records.
      2. Baseline statistical analysis (total units, allocated units, availability ratio).
      3. Shortage identification (filtering resources below emergency safety threshold).
      4. Multi-key sorting (Merge Sort by urgency score and available units).
      5. Binary Search execution on sorted data for rapid threshold and item lookup.
      6. Formulate actionable disaster response logistics recommendations.
    """

    def __init__(self, raw_dataset=None):
        self.raw_data = copy.deepcopy(raw_dataset if raw_dataset is not None else SAMPLE_DISASTER_RESOURCES)
        self.sorted_by_id = []
        self.sorted_by_stock = []
        self.sorted_by_urgency = []
        self.analysis_report = {}

    def run_complete_analysis_pipeline(self, critical_stock_threshold=300):
        """Executes the full data analysis workflow."""
        print("\n" + "=" * 78)
        print(" [DATA ANALYSIS WORKFLOW] DISASTER LOGISTICS RESOURCE INTELLIGENCE ")
        print("=" * 78)

        # ----------------------------------------------------------------------
        # STEP 1: Ingestion & Baseline Statistical Summary
        # ----------------------------------------------------------------------
        total_items = len(self.raw_data)
        total_stock = sum(item["total_units"] for item in self.raw_data)
        total_allocated = sum(item["allocated_units"] for item in self.raw_data)
        total_available = sum(item["available_units"] for item in self.raw_data)
        avg_available = total_available / total_items if total_items else 0
        overall_allocation_pct = (total_allocated / total_stock * 100) if total_stock else 0

        print(f"\n[STEP 1: INGESTION & BASELINE STATISTICS]")
        print(f"  • Total Distinct Resource Batches : {total_items}")
        print(f"  • Total Initial Stock Inventory   : {total_stock:,} units")
        print(f"  • Total Currently Allocated Stock : {total_allocated:,} units ({overall_allocation_pct:.1f}%)")
        print(f"  • Total Readily Available Stock   : {total_available:,} units")
        print(f"  • Average Available per Batch     : {avg_available:.1f} units")

        # ----------------------------------------------------------------------
        # STEP 2: Linear Scanning & Shortage Identification
        # ----------------------------------------------------------------------
        print(f"\n[STEP 2: DEFICIT SCANNING (Reserve Threshold: < {critical_stock_threshold} units)]")
        shortages = []
        for item in self.raw_data:
            if item["available_units"] < critical_stock_threshold:
                shortages.append(item)

        print(f"  • Identified {len(shortages)} vulnerable resource batches below reserve threshold:")
        for item in shortages:
            print(f"    - [{item['resource_id']}] {item['name']:<28} | Avail: {item['available_units']:>4} {item['unit_type']:<15} | Urgency: {item['urgency']}")

        # ----------------------------------------------------------------------
        # STEP 3: Multi-Key Sorting (Merge Sort for Guaranteed O(n log n) Stability)
        # ----------------------------------------------------------------------
        print(f"\n[STEP 3: MULTI-KEY SORTING VIA MERGE SORT]")
        print("  Applying Merge Sort with Composite Priority Key:")
        print("  Key = (-urgency_score, available_units) -> Critical first, then lowest stock first.")

        sort_metrics = {"splits": 0, "merges": 0, "comparisons": 0}
        self.sorted_by_urgency = MergeSort.sort(
            self.raw_data,
            key_fn=lambda x: (-x["urgency_score"], x["available_units"]),
            reverse=False,
            metrics=sort_metrics
        )

        print(f"  • Merge Sort Completed in {sort_metrics['comparisons']} comparisons ({sort_metrics['splits']} splits, {sort_metrics['merges']} merges).")
        print("\n  --- Prioritized Emergency Dispatch Order ---")
        for rank, item in enumerate(self.sorted_by_urgency, 1):
            print(f"   #{rank:02d} | [{item['resource_id']}] {item['name']:<28} | Urgency: {item['urgency']:<8} (Score: {item['urgency_score']}) | Avail: {item['available_units']:>4}")

        # Also sort canonically by id_num to prepare for Binary Search
        self.sorted_by_id = MergeSort.sort(self.raw_data, key_fn=lambda x: x["id_num"])
        # Also sort by available_units ascending
        self.sorted_by_stock = MergeSort.sort(self.raw_data, key_fn=lambda x: x["available_units"])

        # ----------------------------------------------------------------------
        # STEP 4: Targeted Fast Retrieval via Binary Search
        # ----------------------------------------------------------------------
        print(f"\n[STEP 4: TARGETED LOOKUP VIA BINARY SEARCH ON SORTED INDEX]")
        target_search_id = 103  # First Aid Medical Kits
        print(f"  Executing Binary Search for Resource ID #{target_search_id} on O(n log n) sorted catalog...")

        found_item, idx, comps, trace = BinarySearchEngine.binary_search_by_id_iterative(
            self.sorted_by_id, target_search_id
        )

        if found_item:
            print(f"  • Search SUCCESSFUL at Sorted Index [{idx}] in only {comps} comparison(s)!")
            print(f"    Item Details: {found_item['name']} ({found_item['resource_id']})")
            print(f"    Category    : {found_item['category']} | Bay: {found_item['warehouse_bay']}")
            print(f"    Available   : {found_item['available_units']} {found_item['unit_type']}")
        else:
            print(f"  • Resource #{target_search_id} not found.")

        # ----------------------------------------------------------------------
        # STEP 5: Analytical Decision Report
        # ----------------------------------------------------------------------
        critical_items = [x for x in self.sorted_by_urgency if x["urgency_score"] == 4]
        self.analysis_report = {
            "total_batches": total_items,
            "total_available_units": total_available,
            "critical_items_count": len(critical_items),
            "highest_priority_dispatch": self.sorted_by_urgency[0]["name"] if self.sorted_by_urgency else None,
            "lowest_stock_item": self.sorted_by_stock[0]["name"] if self.sorted_by_stock else None
        }

        print(f"\n[STEP 5: EMERGENCY ALLOCATION DIRECTIVE REPORT]")
        print(f"  1. Immediate Dispatch Priority : {self.analysis_report['highest_priority_dispatch']} (Critical Urgency)")
        print(f"  2. Urgent Resupply Requisition : {self.analysis_report['lowest_stock_item']} ({self.sorted_by_stock[0]['available_units']} units remaining)")
        print(f"  3. Category Safety Status      : {len(critical_items)} Critical category supplies require continuous monitoring.")
        print("=" * 78)

        return self.analysis_report


# ==============================================================================
# TOPIC 4: HEAP / PRIORITY-BASED PROCESSING (Basic Usage Only)
# ==============================================================================

class ResourceMinHeap:
    """
    Min-Heap Implementation for Disaster Resource Replenishment.
    Structure: Complete Binary Tree mapped sequentially to a Python list.
    Heap Property: parent <= children (root is always the minimum element).
    Formulas:
      - parent(i)      = (i - 1) // 2
      - left_child(i)  = 2 * i + 1
      - right_child(i) = 2 * i + 2
    Disaster Logistics Purpose:
      Always surfaces the commodity with the lowest available stock for immediate resupply.
    Complexities:
      - Peek (view lowest stock): O(1)
      - Insert: O(log n)
      - Extract Min: O(log n)
    """

    def __init__(self):
        self.heap = []

    def size(self):
        return len(self.heap)

    def is_empty(self):
        return len(self.heap) == 0

    def peek(self):
        """Returns the item with minimum available stock without removing it. O(1)"""
        if self.is_empty():
            return None
        return self.heap[0]

    def insert(self, record):
        """
        Inserts a new resource record into the Min-Heap and bubbles it up.
        Time Complexity: O(log n)
        """
        self.heap.append(record)
        self._bubble_up(len(self.heap) - 1)

    def extract_min(self):
        """
        Removes and returns the resource record with the minimum available stock.
        Time Complexity: O(log n)
        """
        if self.is_empty():
            return None
        if len(self.heap) == 1:
            return self.heap.pop()

        root_min = self.heap[0]
        # Move last element to root and sink it down
        self.heap[0] = self.heap.pop()
        self._sink_down(0)
        return root_min

    def _bubble_up(self, index):
        parent_idx = (index - 1) // 2
        while index > 0 and self.heap[index]["available_units"] < self.heap[parent_idx]["available_units"]:
            # Swap
            self.heap[index], self.heap[parent_idx] = self.heap[parent_idx], self.heap[index]
            index = parent_idx
            parent_idx = (index - 1) // 2

    def _sink_down(self, index):
        smallest = index
        left = 2 * index + 1
        right = 2 * index + 2
        n = len(self.heap)

        if left < n and self.heap[left]["available_units"] < self.heap[smallest]["available_units"]:
            smallest = left

        if right < n and self.heap[right]["available_units"] < self.heap[smallest]["available_units"]:
            smallest = right

        if smallest != index:
            self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]
            self._sink_down(smallest)

    def display(self):
        """Displays internal array structure of the Min-Heap."""
        if self.is_empty():
            print("   [Min-Heap is Empty]")
            return
        print(f"   --- Resource Stock Min-Heap ({len(self.heap)} items) ---")
        for idx, item in enumerate(self.heap):
            print(f"   [{idx:02d}] {item['name']:<28} | Avail Stock: {item['available_units']:>4} {item['unit_type']}")


class EmergencyRequestMaxHeap:
    """
    Max-Heap Implementation for Emergency Dispatch Prioritization.
    Heap Property: parent >= children (root is always highest priority request).
    Disaster Logistics Purpose:
      Ensures that life-threatening emergency requests with high priority scores
      are dispatched ahead of routine low-urgency requisitions, preventing FIFO starvation.
    Priority Metric:
      Calculated as: (urgency_weight * 25) + min(quantity, 100)
    """

    def __init__(self):
        self.heap = []

    def size(self):
        return len(self.heap)

    def is_empty(self):
        return len(self.heap) == 0

    @staticmethod
    def calculate_priority_score(request):
        """Calculates dynamic numerical priority score for an emergency request."""
        urgency_map = {"Critical": 4, "High": 3, "Medium": 2, "Low": 1}
        weight = urgency_map.get(request.get("urgency", "Medium"), 2)
        qty = request.get("quantity", 0)
        return (weight * 25) + min(qty, 100)

    def insert(self, request):
        """
        Inserts an emergency request into the Max-Heap.
        Time Complexity: O(log n)
        """
        score = self.calculate_priority_score(request)
        entry = {
            "score": score,
            "request_id": request.get("request_id", "REQ-UNK"),
            "resource_id": request.get("resource_id", ""),
            "name": request.get("name", ""),
            "quantity": request.get("quantity", 0),
            "destination": request.get("destination", "Field Depot"),
            "urgency": request.get("urgency", "Medium")
        }
        self.heap.append(entry)
        self._bubble_up(len(self.heap) - 1)

    def extract_max(self):
        """
        Extracts the emergency request with the highest priority score.
        Time Complexity: O(log n)
        """
        if self.is_empty():
            return None
        if len(self.heap) == 1:
            return self.heap.pop()

        highest = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sink_down(0)
        return highest

    def peek(self):
        """Returns the highest priority request without removing it. O(1)"""
        return self.heap[0] if not self.is_empty() else None

    def _bubble_up(self, index):
        parent_idx = (index - 1) // 2
        while index > 0 and self.heap[index]["score"] > self.heap[parent_idx]["score"]:
            self.heap[index], self.heap[parent_idx] = self.heap[parent_idx], self.heap[index]
            index = parent_idx
            parent_idx = (index - 1) // 2

    def _sink_down(self, index):
        largest = index
        left = 2 * index + 1
        right = 2 * index + 2
        n = len(self.heap)

        if left < n and self.heap[left]["score"] > self.heap[largest]["score"]:
            largest = left

        if right < n and self.heap[right]["score"] > self.heap[largest]["score"]:
            largest = right

        if largest != index:
            self.heap[index], self.heap[largest] = self.heap[largest], self.heap[index]
            self._sink_down(largest)

    def display(self):
        if self.is_empty():
            print("   [Emergency Priority Max-Heap is Empty]")
            return
        print(f"   --- Emergency Dispatch Priority Max-Heap ({len(self.heap)} requests) ---")
        for idx, item in enumerate(self.heap):
            print(f"   [{idx:02d}] Priority Score: {item['score']:>3} pts | [{item['request_id']}] {item['quantity']}x {item['name']} -> {item['destination']} ({item['urgency']})")


# ==============================================================================
# VERIFICATION & COMPARISON BENCHMARKS
# ==============================================================================

class SearchAndSortBenchmark:
    """Provides side-by-side empirical performance comparisons."""

    @staticmethod
    def compare_linear_vs_binary(dataset, target_id_num=107):
        """Runs side-by-side comparison between Linear Search and Binary Search."""
        print("\n" + "=" * 78)
        print(" [SEARCH COMPARISON] LINEAR SEARCH vs. BINARY SEARCH ")
        print("=" * 78)

        # Linear Search on unsorted data
        lin_item, lin_idx, lin_comps = LinearSearchEngine.search_by_id(dataset, target_id_num)

        # Prepare sorted data for binary search
        sorted_data = MergeSort.sort(dataset, key_fn=lambda x: x["id_num"])
        bin_item, bin_idx, bin_comps, trace = BinarySearchEngine.binary_search_by_id_iterative(sorted_data, target_id_num)

        print(f"\nTarget Search ID: #{target_id_num}")
        print(f"{'-' * 78}")
        print(f"{'Algorithm':<22} | {'Found Index':<12} | {'Comparisons':<14} | {'Time Complexity'}")
        print(f"{'-' * 78}")
        print(f"{'Linear Search':<22} | {str(lin_idx):<12} | {str(lin_comps):<14} | O(n)")
        print(f"{'Binary Search':<22} | {str(bin_idx):<12} | {str(bin_comps):<14} | O(log n)")
        print(f"{'-' * 78}")

        print("\nStep-by-Step Binary Search Trace Log:")
        for step in trace:
            print(f"  Pass {step['iteration']}: Range [{step['low_idx']}..{step['high_idx']}] -> Mid [{step['mid_idx']}] (ID: {step['mid_value']}) vs Target {step['target']}")

        print(f"\nAlgorithmic Takeaway: Binary Search halved the search space every step, requiring only {bin_comps} comparisons")
        print(f"                      compared to {lin_comps} comparisons for Linear Search.")


# ==============================================================================
# AUTOMATED PHASE 3 DEMO RUNNER
# ==============================================================================

def run_phase3_demo():
    """
    Executes a comprehensive, educational demonstration of all Phase 3 topics:
      1. Linear Search and Binary Search implementation & benchmark comparison.
      2. Merge Sort and Quick Sort applications on disaster resource inventories.
      3. Integrated Data Analysis Workflow.
      4. Min-Heap and Max-Heap priority-based processing.
    """
    print("\n" + "#" * 78)
    print(" DISASTER RESOURCE ALLOCATION SYSTEM (DRAS) ".center(78, "#"))
    print(" PHASE 3: Data Processing using Searching and Sorting (CLO3) ".center(78, "#"))
    print("#" * 78)

    raw_resources = copy.deepcopy(SAMPLE_DISASTER_RESOURCES)

    # --------------------------------------------------------------------------
    # TOPIC 1: SEARCHING ALGORITHMS
    # --------------------------------------------------------------------------
    print("\n" + "=" * 78)
    print(" [TOPIC 1] IMPLEMENTING LINEAR SEARCH & BINARY SEARCH ")
    print("=" * 78)

    print("\n1.1 Linear Search (Sequential scan on unsorted dataset):")
    target_rid = "RES-106"
    record, idx, comps = LinearSearchEngine.search_by_id(raw_resources, target_rid)
    print(f"   Target ID        : {target_rid}")
    print(f"   Linear Search    : Found '{record['name']}' at Index {idx}")
    print(f"   Comparisons Made : {comps} steps (O(n) scan across list)")

    print("\n1.2 Keyword Substring Search (Locating medical items):")
    matches, comps = LinearSearchEngine.search_by_name(raw_resources, "medical")
    print(f"   Matches for 'medical' ({len(matches)} found in {comps} checks):")
    for pos, m in matches:
        print(f"     - Index {pos}: [{m['resource_id']}] {m['name']} ({m['available_units']} {m['unit_type']})")

    print("\n1.3 Binary Search (Divide-and-Conquer on sorted array):")
    sorted_catalog = MergeSort.sort(raw_resources, key_fn=lambda x: x["id_num"])
    target_id_num = 107
    found_bin, b_idx, b_comps, trace = BinarySearchEngine.binary_search_by_id_iterative(sorted_catalog, target_id_num)
    print(f"   Precondition     : Dataset sorted by 'id_num' [{', '.join(str(x['id_num']) for x in sorted_catalog)}]")
    print(f"   Target ID Num    : {target_id_num}")
    print(f"   Binary Search    : Found '{found_bin['name']}' at Sorted Index {b_idx}")
    print(f"   Comparisons Made : {b_comps} comparisons (O(log n) efficiency)")

    SearchAndSortBenchmark.compare_linear_vs_binary(raw_resources, target_id_num=107)

    # --------------------------------------------------------------------------
    # TOPIC 2: SORTING TECHNIQUES
    # --------------------------------------------------------------------------
    print("\n" + "=" * 78)
    print(" [TOPIC 2] APPLYING SORTING TECHNIQUES (MERGE SORT & QUICK SORT) ")
    print("=" * 78)

    print("\n2.1 Merge Sort: Sort Resources by Available Stock (Ascending):")
    print("    Used to immediately detect severely depleted commodities.")
    merge_metrics = {"splits": 0, "merges": 0, "comparisons": 0}
    sorted_stock_merge = MergeSort.sort(
        raw_resources,
        key_fn=lambda x: x["available_units"],
        reverse=False,
        metrics=merge_metrics
    )
    print(f"    Merge Sort Metrics: {merge_metrics['splits']} splits, {merge_metrics['merges']} merges, {merge_metrics['comparisons']} comparisons.")
    for idx, r in enumerate(sorted_stock_merge, 1):
        print(f"    [{idx}] {r['name']:<28} | Stock: {r['available_units']:>4} {r['unit_type']:<15} | Urgency: {r['urgency']}")

    print("\n2.2 Quick Sort: Sort Resources by Urgency Score (Descending):")
    print("    Used to stage life-saving critical relief supplies first.")
    sorted_urgency_quick, quick_metrics = QuickSort.sort(
        raw_resources,
        key_fn=lambda x: x["urgency_score"],
        reverse=True
    )
    print(f"    Quick Sort Metrics: {quick_metrics['partitions']} partitions, {quick_metrics['swaps']} swaps, {quick_metrics['comparisons']} comparisons.")
    for idx, r in enumerate(sorted_urgency_quick, 1):
        print(f"    [{idx}] [{r['resource_id']}] {r['name']:<28} | Urgency: {r['urgency']:<8} (Score {r['urgency_score']}) | Bay: {r['warehouse_bay']}")

    print("\n2.3 Insertion Sort: Incremental Batch Insertion (Simulation):")
    inserted_list, ins_metrics = InsertionSort.sort(raw_resources, key_fn=lambda x: x["available_units"])
    print(f"    Insertion Sort completed in {ins_metrics['comparisons']} comparisons and {ins_metrics['shifts']} shifts (O(1) space).")

    # --------------------------------------------------------------------------
    # TOPIC 3: DATA ANALYSIS WORKFLOW
    # --------------------------------------------------------------------------
    workflow = DisasterDataAnalysisWorkflow(raw_resources)
    workflow.run_complete_analysis_pipeline(critical_stock_threshold=300)

    # --------------------------------------------------------------------------
    # TOPIC 4: HEAP / PRIORITY-BASED PROCESSING
    # --------------------------------------------------------------------------
    print("\n" + "=" * 78)
    print(" [TOPIC 4] HEAP & PRIORITY-BASED PROCESSING (BASIC USAGE) ")
    print("=" * 78)

    print("\n4.1 Resource Replenishment Min-Heap (Lowest stock extracted first):")
    min_heap = ResourceMinHeap()
    for item in raw_resources:
        min_heap.insert(item)

    print(f"   Loaded {min_heap.size()} resource batches into Min-Heap.")
    min_heap.display()

    print("\n   [*] Peeking Root (Lowest Stock in Disaster Zone):")
    root_item = min_heap.peek()
    print(f"       Root Item: {root_item['name']} ({root_item['available_units']} units remaining)")

    print("\n   [*] Extracting Top 3 Critical Replenishment Requisitions in Priority Order:")
    for rank in range(1, 4):
        extracted = min_heap.extract_min()
        print(f"       Replenish #{rank}: {extracted['name']} -> Only {extracted['available_units']} {extracted['unit_type']} left! (Bay: {extracted['warehouse_bay']})")

    print("\n4.2 Emergency Request Max-Heap (Highest priority score served first):")
    max_heap = EmergencyRequestMaxHeap()
    dest_list = ["Refugee Camp North", "Field Hospital 1", "Triage Center 3", "Shelter Alpha", "Mobile Clinic Delta"]
    sample_requests = []
    for idx, r in enumerate(SAMPLE_DISASTER_RESOURCES[:5]):
        sample_requests.append({
            "request_id": f"REQ-{201+idx}",
            "name": r["name"],
            "quantity": [150, 40, 30, 80, 10][idx % 5],
            "destination": dest_list[idx % len(dest_list)],
            "urgency": r.get("urgency", "High")
        })

    for req in sample_requests:
        max_heap.insert(req)

    max_heap.display()

    print("\n   [*] Emergency Dispatcher Servicing Requests in Priority-Order (Extract Max):")
    dispatch_num = 1
    while not max_heap.is_empty():
        highest_req = max_heap.extract_max()
        print(f"       Dispatch #{dispatch_num:02d} -> [{highest_req['request_id']}] {highest_req['name']} | "
              f"Qty: {highest_req['quantity']} -> {highest_req['destination']} | "
              f"Priority Score: {highest_req['score']} ({highest_req['urgency']})")
        dispatch_num += 1

    print("\n" + "=" * 78)
    print(" [COMPLETED] Phase 3: Data Processing using Searching and Sorting executed successfully!")
    print("=" * 78)


if __name__ == "__main__":
    run_phase3_demo()
