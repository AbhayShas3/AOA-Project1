import time
import sys
from greedy_cooling import Rack, CoolingUnit, DataCenter
import matplotlib.pyplot as plt
import numpy as np

def generate_test_data(n_racks, k_units):
    """Generate test data with n racks and k cooling units"""
    racks = [
        Rack(f"RACK_{i:04d}", 
             current_temp=35 + (i % 15),
             rise_rate=0.5 + (i % 20) * 0.1,
             critical_temp=50,
             target_temp=27,
             power_draw=10)
        for i in range(n_racks)
    ]
    
    units = [
        CoolingUnit(f"CU_{i}", capacity_kw=10)
        for i in range(k_units)
    ]
    
    return racks, units


def measure_runtime(n_racks, k_units, trials=5):
    """Measure actual runtime for given n and k"""
    times = []
    
    for trial in range(trials):
        racks, units = generate_test_data(n_racks, k_units)
        dc = DataCenter(racks, units)
        
        start_time = time.perf_counter()
        dc.greedy_cooling_allocation()
        end_time = time.perf_counter()
        
        elapsed = (end_time - start_time) * 1000  # Convert to milliseconds
        times.append(elapsed)
    
    avg_time = np.mean(times)
    std_time = np.std(times)
    
    return avg_time, std_time


def run_experimental_analysis():
    """Run comprehensive experimental analysis"""
    print("\n" + "="*80)
    print("EXPERIMENTAL RUNTIME ANALYSIS")
    print("="*80)
    
    # Test varying n with fixed k
    print("\n1. VARYING NUMBER OF RACKS (n) with k=2 fixed")
    print("-" * 80)
    
    n_values = [100, 200, 500, 1000, 2000, 5000, 10000]
    k_fixed = 2
    times_n = []
    
    print(f"{'n (racks)':<15} {'Time (ms)':<15} {'Time per rack (μs)':<20}")
    print("-" * 80)
    
    for n in n_values:
        avg_time, std_time = measure_runtime(n, k_fixed, trials=3)
        times_n.append(avg_time)
        time_per_rack = (avg_time / n) * 1000  # Convert to microseconds
        print(f"{n:<15} {avg_time:<15.4f} {time_per_rack:<20.4f}")
    
    # Test varying k with fixed n
    print("\n2. VARYING NUMBER OF COOLING UNITS (k) with n=1000 fixed")
    print("-" * 80)
    
    k_values = [1, 2, 5, 10, 20, 50]
    n_fixed = 1000
    times_k = []
    
    print(f"{'k (units)':<15} {'Time (ms)':<15} {'Time per unit (ms)':<20}")
    print("-" * 80)
    
    for k in k_values:
        avg_time, std_time = measure_runtime(n_fixed, k, trials=3)
        times_k.append(avg_time)
        time_per_unit = avg_time / k
        print(f"{k:<15} {avg_time:<15.4f} {time_per_unit:<20.4f}")
    
    return n_values, times_n, k_values, times_k


# ============================================================================
# SECTION 3: COMPLEXITY VERIFICATION
# ============================================================================

def verify_complexity(n_values, times_n):
    """Verify that experimental times match O(n log n) prediction"""
    print("\n3. COMPLEXITY VERIFICATION: O(n log n)")
    print("-" * 80)
    
    print(f"{'n':<15} {'Observed Time':<20} {'Predicted O(n log n)':<25} {'Ratio':<15}")
    print("-" * 80)
    
    # Normalize to first data point
    c = times_n[0] / (n_values[0] * np.log2(n_values[0]))
    
    for i, n in enumerate(n_values):
        observed = times_n[i]
        predicted = c * n * np.log2(n)
        ratio = observed / predicted if predicted > 0 else 0
        print(f"{n:<15} {observed:<20.4f} {predicted:<25.4f} {ratio:<15.2f}x")


def verify_k_linearity(k_values, times_k):
    """Verify that time increases linearly with k"""
    print("\n4. LINEARITY VERIFICATION: O(k) component")
    print("-" * 80)
    
    print(f"{'k':<15} {'Observed Time':<20} {'Ratio to k':<20} {'Linear fit':<15}")
    print("-" * 80)
    
    # Linear regression: time = a + b*k
    coeffs = np.polyfit(k_values, times_k, 1)
    b = coeffs[0]  # slope
    a = coeffs[1]  # intercept
    
    for i, k in enumerate(k_values):
        observed = times_k[i]
        predicted = a + b * k
        ratio = observed / k if k > 0 else 0
        print(f"{k:<15} {observed:<20.4f} {ratio:<20.4f} {predicted:<15.4f}")


# ============================================================================
# SECTION 5: VISUALIZATION
# ============================================================================

def plot_runtime_analysis(n_values, times_n, k_values, times_k):
    """Create visualization of runtime analysis"""
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(14, 10))
    
    # Plot 1: Time vs n (linear scale)
    ax1.plot(n_values, times_n, 'b-o', linewidth=2, markersize=8, label='Observed')
    c = times_n[0] / (n_values[0] * np.log2(n_values[0]))
    predicted_n = [c * n * np.log2(n) for n in n_values]
    ax1.plot(n_values, predicted_n, 'r--s', linewidth=2, markersize=6, label='O(n log n)')
    ax1.set_xlabel('Number of Racks (n)', fontsize=11, fontweight='bold')
    ax1.set_ylabel('Runtime (ms)', fontsize=11, fontweight='bold')
    ax1.set_title('Runtime vs Number of Racks', fontsize=12, fontweight='bold')
    ax1.legend(fontsize=10)
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: Time vs n (log scale)
    ax2.loglog(n_values, times_n, 'b-o', linewidth=2, markersize=8, label='Observed')
    ax2.loglog(n_values, predicted_n, 'r--s', linewidth=2, markersize=6, label='O(n log n)')
    ax2.set_xlabel('n (log scale)', fontsize=11, fontweight='bold')
    ax2.set_ylabel('Time (ms, log scale)', fontsize=11, fontweight='bold')
    ax2.set_title('Runtime vs n (Log-Log Scale)', fontsize=12, fontweight='bold')
    ax2.legend(fontsize=10)
    ax2.grid(True, alpha=0.3, which='both')
    
    # Plot 3: Time vs k (linear)
    ax3.plot(k_values, times_k, 'g-o', linewidth=2, markersize=8, label='Observed')
    coeffs = np.polyfit(k_values, times_k, 1)
    predicted_k = [coeffs[1] + coeffs[0] * k for k in k_values]
    ax3.plot(k_values, predicted_k, 'm--s', linewidth=2, markersize=6, label='Linear Fit')
    ax3.set_xlabel('Number of Cooling Units (k)', fontsize=11, fontweight='bold')
    ax3.set_ylabel('Runtime (ms)', fontsize=11, fontweight='bold')
    ax3.set_title('Runtime vs Number of Cooling Units', fontsize=12, fontweight='bold')
    ax3.legend(fontsize=10)
    ax3.grid(True, alpha=0.3)
    
    # Plot 4: Normalized Time per Rack
    time_per_rack = [(times_n[i] / n_values[i]) * 1000 for i in range(len(n_values))]
    ax4.plot(n_values, time_per_rack, 'c-o', linewidth=2, markersize=8, label='Time per Rack')
    ax4.set_xlabel('Number of Racks (n)', fontsize=11, fontweight='bold')
    ax4.set_ylabel('Time per Rack (μs)', fontsize=11, fontweight='bold')
    ax4.set_title('Normalized Time per Rack vs n', fontsize=12, fontweight='bold')
    ax4.legend(fontsize=10)
    ax4.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('runtime_analysis.png', dpi=300, bbox_inches='tight')
    print("\n✓ Saved: runtime_analysis.png")
    plt.close()

if __name__ == "__main__":
   # print(MATHEMATICAL_ANALYSIS)
    
    # Run experimental analysis
    n_values, times_n, k_values, times_k = run_experimental_analysis()
    
    # Verify complexity
    verify_complexity(n_values, times_n)
    verify_k_linearity(k_values, times_k)
    
    # Create visualization
    print("\n" + "="*80)
    print("GENERATING VISUALIZATIONS...")
    print("="*80)
    plot_runtime_analysis(n_values, times_n, k_values, times_k)