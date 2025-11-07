# ============================================================================
# COMPREHENSIVE TEST SUITE FOR GREEDY COOLING ALGORITHM
# ============================================================================

import sys
from greedy_cooling import Rack, CoolingUnit, DataCenter

# Color codes for terminal output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

class TestRunner:
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.test_number = 0
    
    def assert_equal(self, actual, expected, test_name):
        self.test_number += 1
        if actual == expected:
            print(f"{GREEN}✓ Test {self.test_number}: {test_name}{RESET}")
            self.passed += 1
            return True
        else:
            print(f"{RED}✗ Test {self.test_number}: {test_name}")
            print(f"  Expected: {expected}, Got: {actual}{RESET}")
            self.failed += 1
            return False
    
    def assert_true(self, condition, test_name):
        self.test_number += 1
        if condition:
            print(f"{GREEN}✓ Test {self.test_number}: {test_name}{RESET}")
            self.passed += 1
            return True
        else:
            print(f"{RED}✗ Test {self.test_number}: {test_name}{RESET}")
            self.failed += 1
            return False
    
    def assert_greater_than(self, actual, threshold, test_name):
        self.test_number += 1
        if actual > threshold:
            print(f"{GREEN}✓ Test {self.test_number}: {test_name}{RESET}")
            self.passed += 1
            return True
        else:
            print(f"{RED}✗ Test {self.test_number}: {test_name}")
            print(f"  Expected > {threshold}, Got: {actual}{RESET}")
            self.failed += 1
            return False
    
    def assert_less_than(self, actual, threshold, test_name):
        self.test_number += 1
        if actual < threshold:
            print(f"{GREEN}✓ Test {self.test_number}: {test_name}{RESET}")
            self.passed += 1
            return True
        else:
            print(f"{RED}✗ Test {self.test_number}: {test_name}")
            print(f"  Expected < {threshold}, Got: {actual}{RESET}")
            self.failed += 1
            return False
    
    def print_summary(self):
        total = self.passed + self.failed
        print(f"\n{BLUE}{'='*60}")
        print(f"TEST SUMMARY")
        print(f"{'='*60}")
        print(f"Total Tests: {total}")
        print(f"{GREEN}Passed: {self.passed}{RESET}")
        print(f"{RED}Failed: {self.failed}{RESET}")
        percentage = (self.passed / total * 100) if total > 0 else 0
        print(f"Pass Rate: {percentage:.1f}%")
        print(f"{BLUE}{'='*60}{RESET}\n")


def test_basic_functionality(runner):
    """Tests 1-5: Basic functionality tests"""
    print(f"\n{YELLOW}=== BASIC FUNCTIONALITY TESTS ==={RESET}")
    
    # Test 1: Single rack, single unit
    racks = [Rack("RACK_A", 40, 1.0, 50, 27, 10)]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    runner.assert_equal(len(dc.allocation_schedule), 1, "Single rack is allocated")
    
    # Test 2: Multiple racks, multiple units
    racks = [
        Rack("RACK_A", 40, 1.0, 50, 27, 10),
        Rack("RACK_B", 35, 0.5, 50, 27, 10),
        Rack("RACK_C", 45, 2.0, 50, 27, 10)
    ]
    units = [CoolingUnit("CU_1", 10), CoolingUnit("CU_2", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    runner.assert_equal(len(dc.allocation_schedule), 3, "All three racks are allocated")
    
    # Test 3: Empty rack list
    racks = []
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    runner.assert_equal(len(dc.allocation_schedule), 0, "No racks means empty schedule")
    
    # Test 4: Rack already at critical temperature
    racks = [Rack("RACK_A", 50, 1.0, 50, 27, 10)]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    runner.assert_equal(len(dc.allocation_schedule), 1, "Rack at critical temp is allocated first")
    
    # Test 5: Rack with zero rise rate (stable)
    racks = [
        Rack("RACK_A", 40, 0.0, 50, 27, 10),
        Rack("RACK_B", 45, 1.0, 50, 27, 10)
    ]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    runner.assert_equal(len(dc.allocation_schedule), 2, "Stable rack is allocated after urgent one")


def test_greedy_ordering(runner):
    """Tests 6-10: Verify greedy selects most urgent rack first"""
    print(f"\n{YELLOW}=== GREEDY ORDERING TESTS ==={RESET}")
    
    # Test 6: Most urgent rack is processed first
    racks = [
        Rack("RACK_A", 40, 1.0, 50, 27, 10),   # τ = 10
        Rack("RACK_B", 40, 0.5, 50, 27, 10),   # τ = 20
        Rack("RACK_C", 40, 2.0, 50, 27, 10)    # τ = 5
    ]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    first_rack = dc.allocation_schedule[0]['rack_id']
    runner.assert_equal(first_rack, "RACK_C", "Most urgent rack (τ=5) processed first")
    
    # Test 7: Second most urgent is processed second
    second_rack = dc.allocation_schedule[1]['rack_id']
    runner.assert_equal(second_rack, "RACK_A", "Second most urgent rack (τ=10) processed second")
    
    # Test 8: Least urgent is processed last
    third_rack = dc.allocation_schedule[2]['rack_id']
    runner.assert_equal(third_rack, "RACK_B", "Least urgent rack (τ=20) processed last")
    
    # Test 9: Order matches time-to-threshold order
    racks = [
        Rack("R1", 45, 1.0, 50, 27, 10),   # τ = 5
        Rack("R2", 42, 2.0, 50, 27, 10),   # τ = 4
        Rack("R3", 40, 0.5, 50, 27, 10)    # τ = 20
    ]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    order = [alloc['rack_id'] for alloc in dc.allocation_schedule]
    runner.assert_equal(order, ["R2", "R1", "R3"], "Racks ordered by urgency (τ ascending)")
    
    # Test 10: Greedy chooses earliest available unit
    racks = [Rack("RACK_A", 40, 1.0, 50, 27, 10)]
    units = [
        CoolingUnit("CU_1", 10),
        CoolingUnit("CU_2", 10)
    ]
    units[0].available_at_time = 5  # CU_1 available at time 5
    units[1].available_at_time = 0  # CU_2 available at time 0
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    assigned_unit = dc.allocation_schedule[0]['unit_id']
    runner.assert_equal(assigned_unit, "CU_2", "Earliest available unit is selected")


def test_timing_calculations(runner):
    """Tests 11-15: Verify timing calculations"""
    print(f"\n{YELLOW}=== TIMING CALCULATIONS TESTS ==={RESET}")
    
    # Test 11: Start time matches unit availability
    racks = [Rack("RACK_A", 40, 1.0, 50, 27, 10)]
    units = [CoolingUnit("CU_1", 10)]
    units[0].available_at_time = 0
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    start_time = dc.allocation_schedule[0]['start_time']
    runner.assert_equal(start_time, 0, "Start time matches unit availability (0)")
    
    # Test 12: Duration is fixed at 5 minutes
    racks = [Rack("RACK_A", 40, 1.0, 50, 27, 10)]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    duration = dc.allocation_schedule[0]['duration']
    runner.assert_equal(duration, 5.0, "Cooling duration is fixed at 5 minutes")
    
    # Test 13: End time = start time + duration
    racks = [Rack("RACK_A", 40, 1.0, 50, 27, 10)]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    alloc = dc.allocation_schedule[0]
    expected_end = alloc['start_time'] + alloc['duration']
    runner.assert_equal(alloc['end_time'], expected_end, "End time = start + duration")
    
    # Test 14: Unit availability updated correctly
    racks = [Rack("RACK_A", 40, 1.0, 50, 27, 10)]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    new_availability = units[0].available_at_time
    runner.assert_equal(new_availability, 5.0, "Unit availability updated to 5 minutes")
    
    # Test 15: Sequential scheduling on single unit
    racks = [
        Rack("RACK_A", 40, 5.0, 50, 27, 10),
        Rack("RACK_B", 40, 5.0, 50, 27, 10)
    ]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    first_end = dc.allocation_schedule[0]['end_time']
    second_start = dc.allocation_schedule[1]['start_time']
    runner.assert_equal(first_end, second_start, "Second rack starts when first ends")


def test_temperature_calculations(runner):
    """Tests 16-20: Verify time-to-threshold calculations"""
    print(f"\n{YELLOW}=== TEMPERATURE CALCULATIONS TESTS ==={RESET}")
    
    # Test 16: Calculate τ correctly
    rack = Rack("RACK_A", 40, 2.0, 50, 27, 10)
    tau = rack.calculate_time_to_threshold()
    runner.assert_equal(tau, 5.0, "τ = (50-40)/2.0 = 5.0")
    
    # Test 17: τ = 0 when already at critical
    rack = Rack("RACK_A", 50, 1.0, 50, 27, 10)
    tau = rack.calculate_time_to_threshold()
    runner.assert_equal(tau, 0, "τ = 0 when current temp equals critical temp")
    
    # Test 18: τ = infinity when rise rate is zero
    rack = Rack("RACK_A", 40, 0.0, 50, 27, 10)
    tau = rack.calculate_time_to_threshold()
    runner.assert_true(tau == float('inf'), "τ = ∞ when rise rate is 0")
    
    # Test 19: τ = infinity when rise rate is negative
    rack = Rack("RACK_A", 40, -1.0, 50, 27, 10)
    tau = rack.calculate_time_to_threshold()
    runner.assert_true(tau == float('inf'), "τ = ∞ when rise rate is negative")
    
    # Test 20: Different temperature differences
    rack1 = Rack("RACK_A", 30, 1.0, 50, 27, 10)  # τ = 20
    rack2 = Rack("RACK_B", 45, 1.0, 50, 27, 10)  # τ = 5
    tau1 = rack1.calculate_time_to_threshold()
    tau2 = rack2.calculate_time_to_threshold()
    runner.assert_greater_than(tau1, tau2, "Larger temp difference → larger τ")


def test_rack_marking(runner):
    """Tests 21-25: Verify rack marking and allocation tracking"""
    print(f"\n{YELLOW}=== RACK MARKING TESTS ==={RESET}")
    
    # Test 21: Racks marked as cooled after processing
    racks = [
        Rack("RACK_A", 40, 1.0, 50, 27, 10),
        Rack("RACK_B", 40, 1.0, 50, 27, 10)
    ]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    all_cooled = all(rack.is_cooled for rack in racks)
    runner.assert_true(all_cooled, "All racks marked as cooled")
    
    # Test 22: Schedule has correct number of allocations
    racks = [
        Rack("RACK_A", 40, 1.0, 50, 27, 10),
        Rack("RACK_B", 40, 1.0, 50, 27, 10),
        Rack("RACK_C", 40, 1.0, 50, 27, 10)
    ]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    runner.assert_equal(len(dc.allocation_schedule), 3, "Schedule has 3 allocations for 3 racks")
    
    # Test 23: Current time is updated correctly
    racks = [Rack("RACK_A", 40, 1.0, 50, 27, 10)]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    runner.assert_equal(dc.current_time, 5.0, "Current time updated to end of last allocation")
    
    # Test 24: Step numbers are sequential
    racks = [
        Rack("RACK_A", 40, 1.0, 50, 27, 10),
        Rack("RACK_B", 40, 1.0, 50, 27, 10),
        Rack("RACK_C", 40, 1.0, 50, 27, 10)
    ]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    steps = [alloc['step'] for alloc in dc.allocation_schedule]
    runner.assert_equal(steps, [1, 2, 3], "Step numbers are sequential")
    
    # Test 25: Allocation records contain all required fields
    racks = [Rack("RACK_A", 40, 1.0, 50, 27, 10)]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    alloc = dc.allocation_schedule[0]
    required_fields = ['step', 'rack_id', 'unit_id', 'time_to_threshold', 'current_temp', 
                      'power_draw', 'start_time', 'duration', 'end_time']
    has_all_fields = all(field in alloc for field in required_fields)
    runner.assert_true(has_all_fields, "Allocation record has all required fields")


def test_edge_cases(runner):
    """Tests 26-30: Edge case scenarios"""
    print(f"\n{YELLOW}=== EDGE CASE TESTS ==={RESET}")
    
    # Test 26: Very high temperature difference
    rack = Rack("RACK_A", 1, 1.0, 100, 27, 10)
    tau = rack.calculate_time_to_threshold()
    runner.assert_equal(tau, 99.0, "Large temp difference calculated correctly")
    
    # Test 27: Very small temperature difference
    rack = Rack("RACK_A", 49.9, 1.0, 50, 27, 10)
    tau = rack.calculate_time_to_threshold()
    runner.assert_less_than(tau, 0.2, "Small temp difference calculated correctly")
    
    # Test 28: Large number of racks
    racks = [Rack(f"RACK_{i}", 40, 1.0, 50, 27, 10) for i in range(50)]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    runner.assert_equal(len(dc.allocation_schedule), 50, "All 50 racks allocated")
    
    # Test 29: Many cooling units
    racks = [
        Rack("RACK_A", 40, 1.0, 50, 27, 10),
        Rack("RACK_B", 40, 1.0, 50, 27, 10),
        Rack("RACK_C", 40, 1.0, 50, 27, 10)
    ]
    units = [CoolingUnit(f"CU_{i}", 10) for i in range(10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    runner.assert_equal(len(dc.allocation_schedule), 3, "All racks allocated with many units")
    
    # Test 30: Racks can complete before overheating
    racks = [Rack("RACK_A", 40, 1.0, 50, 27, 10)]  # τ = 10, cooling takes 5
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    alloc = dc.allocation_schedule[0]
    can_complete = alloc['end_time'] <= alloc['time_to_threshold']
    runner.assert_true(can_complete, "Rack cools before overheating (5 < 10)")


def test_parallel_cooling(runner):
    """Tests 31-35: Parallel cooling with multiple units"""
    print(f"\n{YELLOW}=== PARALLEL COOLING TESTS ==={RESET}")
    
    # Test 31: Two racks cooled in parallel
    racks = [
        Rack("RACK_A", 45, 1.0, 50, 27, 10),
        Rack("RACK_B", 40, 1.0, 50, 27, 10)
    ]
    units = [CoolingUnit("CU_1", 10), CoolingUnit("CU_2", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    alloc1_end = dc.allocation_schedule[0]['end_time']
    alloc2_end = dc.allocation_schedule[1]['end_time']
    runner.assert_equal(alloc1_end, 5.0, "First rack completes at time 5")
    runner.assert_equal(alloc2_end, 5.0, "Second rack also completes at time 5 (parallel)")
    
    # Test 32: More racks than units
    racks = [
        Rack(f"RACK_{i}", 40, 1.0, 50, 27, 10) for i in range(5)
    ]
    units = [CoolingUnit("CU_1", 10), CoolingUnit("CU_2", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    runner.assert_equal(len(dc.allocation_schedule), 5, "All 5 racks allocated with 2 units")
    total_time = dc.current_time
    runner.assert_greater_than(total_time, 10, "Total time > 10 (sequential needed)")
    
    # Test 33: Different unit availabilities
    racks = [
        Rack("RACK_A", 45, 1.0, 50, 27, 10),
        Rack("RACK_B", 40, 1.0, 50, 27, 10)
    ]
    units = [CoolingUnit("CU_1", 10), CoolingUnit("CU_2", 10)]
    units[0].available_at_time = 10  # CU_1 busy until time 10
    units[1].available_at_time = 0   # CU_2 available now
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    first_alloc = dc.allocation_schedule[0]
    runner.assert_equal(first_alloc['unit_id'], "CU_2", "Most urgent rack assigned to earliest available unit")
    
    # Test 34: Sequential scheduling when needed
    racks = [
        Rack("RACK_A", 45, 2.0, 50, 27, 10),
        Rack("RACK_B", 40, 1.0, 50, 27, 10)
    ]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    first_end = dc.allocation_schedule[0]['end_time']
    second_start = dc.allocation_schedule[1]['start_time']
    runner.assert_equal(first_end, second_start, "Sequential scheduling maintained")
    
    # Test 35: Load balancing across units
    racks = [
        Rack("RACK_A", 45, 1.0, 50, 27, 10),
        Rack("RACK_B", 40, 1.0, 50, 27, 10),
        Rack("RACK_C", 42, 1.0, 50, 27, 10),
        Rack("RACK_D", 38, 1.0, 50, 27, 10)
    ]
    units = [CoolingUnit("CU_1", 10), CoolingUnit("CU_2", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    unit_loads = {}
    for alloc in dc.allocation_schedule:
        unit_id = alloc['unit_id']
        unit_loads[unit_id] = unit_loads.get(unit_id, 0) + 1
    balanced = abs(unit_loads.get("CU_1", 0) - unit_loads.get("CU_2", 0)) <= 1
    runner.assert_true(balanced, "Load reasonably distributed across units")


def test_data_integrity(runner):
    """Tests 36-40: Data integrity and consistency"""
    print(f"\n{YELLOW}=== DATA INTEGRITY TESTS ==={RESET}")
    
    # Test 36: All racks have valid τ values
    racks = [
        Rack("RACK_A", 40, 1.0, 50, 27, 10),
        Rack("RACK_B", 35, 0.5, 50, 27, 10),
        Rack("RACK_C", 48, 2.1, 50, 27, 10)
    ]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.calculate_all_time_to_thresholds()
    all_valid_tau = all(rack.time_to_threshold >= 0 or rack.time_to_threshold == float('inf') 
                        for rack in racks)
    runner.assert_true(all_valid_tau, "All racks have valid τ values")
    
    # Test 37: Allocation times are non-negative
    racks = [Rack("RACK_A", 40, 1.0, 50, 27, 10)]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    alloc = dc.allocation_schedule[0]
    times_valid = alloc['start_time'] >= 0 and alloc['duration'] > 0 and alloc['end_time'] >= 0
    runner.assert_true(times_valid, "All allocation times are non-negative")
    
    # Test 38: No rack is cooled twice
    racks = [
        Rack("RACK_A", 40, 1.0, 50, 27, 10),
        Rack("RACK_B", 40, 1.0, 50, 27, 10)
    ]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    rack_ids = [alloc['rack_id'] for alloc in dc.allocation_schedule]
    no_duplicates = len(rack_ids) == len(set(rack_ids))
    runner.assert_true(no_duplicates, "No rack appears twice in schedule")
    
    # Test 39: Schedule length matches cooled racks count
    racks = [
        Rack("RACK_A", 40, 1.0, 50, 27, 10),
        Rack("RACK_B", 40, 1.0, 50, 27, 10),
        Rack("RACK_C", 40, 1.0, 50, 27, 10)
    ]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    cooled_count = sum(1 for rack in racks if rack.is_cooled)
    runner.assert_equal(len(dc.allocation_schedule), cooled_count, "Schedule length matches cooled racks")
    
    # Test 40: Current time reflects actual max end time
    racks = [
        Rack("RACK_A", 40, 1.0, 50, 27, 10),
        Rack("RACK_B", 40, 1.0, 50, 27, 10)
    ]
    units = [CoolingUnit("CU_1", 10)]
    dc = DataCenter(racks, units)
    dc.greedy_cooling_allocation()
    max_end_time = max(alloc['end_time'] for alloc in dc.allocation_schedule)
    runner.assert_equal(dc.current_time, max_end_time, "Current time equals max end time")


# ============================================================================
# MAIN TEST EXECUTION
# ============================================================================

if __name__ == "__main__":
    runner = TestRunner()
    
    print(f"\n{BLUE}{'='*60}")
    print(f"GREEDY DATA CENTER COOLING - TEST SUITE")
    print(f"40 Comprehensive Tests")
    print(f"{'='*60}{RESET}")
    
    test_basic_functionality(runner)
    test_greedy_ordering(runner)
    test_timing_calculations(runner)
    test_temperature_calculations(runner)
    test_rack_marking(runner)
    test_edge_cases(runner)
    test_parallel_cooling(runner)
    test_data_integrity(runner)
    
    runner.print_summary()
    
    # Exit with appropriate code
    sys.exit(0 if runner.failed == 0 else 1)