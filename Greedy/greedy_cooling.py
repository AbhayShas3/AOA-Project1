# ============================================================================
# OPTIMIZED GREEDY DATA CENTER COOLING ALGORITHM (O(n log n + nk))
# ============================================================================

import heapq

class Rack:
    """Represents a single server rack in the data center"""
    
    def __init__(self, rack_id, current_temp, rise_rate, critical_temp, target_temp, power_draw):
        self.rack_id = rack_id
        self.current_temp = current_temp
        self.rise_rate = rise_rate
        self.critical_temp = critical_temp
        self.target_temp = target_temp
        self.power_draw = power_draw
        self.time_to_threshold = 0
        self.is_cooled = False
    
    def calculate_time_to_threshold(self):
        """Calculate τ_i: time until rack hits critical temperature"""
        if self.rise_rate <= 0:
            self.time_to_threshold = float('inf')
            return float('inf')
        
        if self.current_temp >= self.critical_temp:
            self.time_to_threshold = 0
            return 0
        
        temp_difference = self.critical_temp - self.current_temp
        self.time_to_threshold = temp_difference / self.rise_rate
        return self.time_to_threshold
    
    def __lt__(self, other):
        """For heap comparison: compare by time_to_threshold"""
        return self.time_to_threshold < other.time_to_threshold


class CoolingUnit:
    """Represents a cooling unit that can cool racks"""
    
    def __init__(self, unit_id, capacity_kw):
        self.unit_id = unit_id
        self.capacity_kw = capacity_kw
        self.available_at_time = 0
        self.currently_cooling = None


class DataCenter:
    """Represents the entire data center with racks and cooling units"""
    
    def __init__(self, racks, cooling_units):
        self.racks = racks
        self.cooling_units = cooling_units
        self.allocation_schedule = []
        self.current_time = 0
    
    def calculate_all_time_to_thresholds(self):
        """Step 1: Calculate time-to-threshold for all racks"""
        for rack in self.racks:
            rack.calculate_time_to_threshold()
    
    def find_next_available_unit(self):
        """Find cooling unit that becomes available soonest - O(k)"""
        next_available_unit = None
        earliest_time = float('inf')
        
        for unit in self.cooling_units:
            if unit.available_at_time < earliest_time:
                earliest_time = unit.available_at_time
                next_available_unit = unit
        
        return next_available_unit
    
    def calculate_cooling_time(self, rack, cooling_unit):
        """Calculate how long it takes to cool a rack"""
        # FIXED COOLING TIME: All racks take the same time to cool
        cooling_time = 5  # minutes (can be any constant)
        return cooling_time
    
    def greedy_cooling_allocation(self):
        """
        OPTIMIZED MAIN GREEDY ALGORITHM - O(n log n + nk)
        
        Time Complexity Breakdown:
        - calculate_all_time_to_thresholds(): O(n)
        - Build heap: O(n)
        - While loop: n iterations
          - heappop: O(log n) per iteration → O(n log n) total
          - find_next_available_unit: O(k) per iteration → O(nk) total
        - Total: O(n + n log n + nk) = O(n log n + nk)
        """
        
        # Step 1: Calculate all time-to-thresholds - O(n)
        self.calculate_all_time_to_thresholds()
        
        # Step 2: Build min-heap of racks sorted by time_to_threshold - O(n)
        # Heap stores tuples of (time_to_threshold, rack) for comparison
        heap = [(rack.time_to_threshold, rack) for rack in self.racks]
        heapq.heapify(heap)
        
        # Step 3: Main loop - O(n log n + nk)
        step_number = 1
        
        while heap:
            # Pop most urgent rack from heap - O(log n)
            _, most_urgent_rack = heapq.heappop(heap)
            
            # Find next available cooling unit - O(k) where k = number of cooling units
            next_unit = self.find_next_available_unit()
            
            if next_unit is None:
                break
            
            # Calculate cooling time - O(1)
            cooling_time = self.calculate_cooling_time(most_urgent_rack, next_unit)
            
            # Determine timing - O(1)
            start_time = next_unit.available_at_time
            end_time = start_time + cooling_time
            
            # Record allocation - O(1)
            allocation = {
                'step': step_number,
                'rack_id': most_urgent_rack.rack_id,
                'unit_id': next_unit.unit_id,
                'time_to_threshold': round(most_urgent_rack.time_to_threshold, 2),
                'current_temp': most_urgent_rack.current_temp,
                'power_draw': most_urgent_rack.power_draw,
                'start_time': round(start_time, 2),
                'duration': round(cooling_time, 2),
                'end_time': round(end_time, 2)
            }
            
            self.allocation_schedule.append(allocation)
            
            # Update unit availability - O(1)
            next_unit.available_at_time = end_time
            
            # Mark rack as cooled - O(1)
            most_urgent_rack.is_cooled = True
            
            # Update current time - O(1)
            self.current_time = max(self.current_time, end_time)
            
            step_number = step_number + 1
    
    def print_allocation_schedule(self):
        """Pretty print the cooling allocation schedule"""
        print("\n" + "=" * 140)
        print("GREEDY COOLING ALLOCATION SCHEDULE (OPTIMIZED O(n log n + nk))")
        print("=" * 140)
        print(f"{'Step':<6} {'Rack':<12} {'Unit':<8} {'τ(min)':<10} {'Temp(°C)':<10} {'Power(kW)':<10} {'Start':<8} {'Duration':<10} {'End':<8}")
        print("-" * 140)
        
        for alloc in self.allocation_schedule:
            print(f"{alloc['step']:<6} {alloc['rack_id']:<12} {alloc['unit_id']:<8} "
                  f"{alloc['time_to_threshold']:<10} {alloc['current_temp']:<10} "
                  f"{alloc['power_draw']:<10} {alloc['start_time']:<8.1f} "
                  f"{alloc['duration']:<10.2f} {alloc['end_time']:<8.1f}")
        
        print("-" * 140)
        
        if self.allocation_schedule:
            total_time = self.current_time
            racks_cooled = len(self.allocation_schedule)
            print(f"Total cooling time: {total_time:.2f} minutes")
            print(f"Racks cooled: {racks_cooled}/{len(self.racks)}")
        
        print("=" * 140 + "\n")


# ============================================================================
# MAIN PROGRAM
# ============================================================================

if __name__ == "__main__":
    # Create racks
    racks = [
        Rack("RACK_A01", 42, 1.2, 50, 27, 15),
        Rack("RACK_B02", 35, 0.5, 50, 27, 8),
        Rack("RACK_C03", 48, 2.1, 50, 27, 22)
    ]
    
    # Create cooling units
    cooling_units = [
        CoolingUnit("CU_1", 10),
        CoolingUnit("CU_2", 10)
    ]
    
    # Create data center
    dc = DataCenter(racks, cooling_units)
    
    # Run greedy algorithm
    dc.greedy_cooling_allocation()
    
    # Print results
    dc.print_allocation_schedule()