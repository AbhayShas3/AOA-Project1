# Greedy Data Center Cooling Algorithm

## Overview

This project implements an optimized greedy algorithm for allocating cooling resources to server racks in a data center. The algorithm prioritizes racks based on their urgency and assigns available cooling units efficiently.

## Files

- `greedy_cooling.py` - Main algorithm implementation
- `test_cooling.py` - Comprehensive test suite with 40 tests
- `runtime_analysis.py` - Performance analysis and runtime measurements

## How It Works

The algorithm calculates the time each rack will reach critical temperature and processes them in order of urgency. Cooling units are assigned to the most critical racks first.

Key features:
- Time complexity: O(n log n + nk) where n is number of racks and k is number of cooling units
- Uses a min-heap to efficiently sort racks by urgency
- Supports parallel cooling with multiple units
- Fixed cooling duration of 5 minutes per rack

## Running the Code

### Main Algorithm
```
python greedy_cooling.py
```

### Run Tests
```
python test_cooling.py
```

### Performance Analysis
```
python runtime_analysis.py
```

## Test Suite

The test suite includes 40 tests covering:
- Basic functionality
- Greedy ordering
- Timing calculations
- Temperature calculations
- Rack marking
- Edge cases
- Parallel cooling
- Data integrity

All tests must pass for the algorithm to be considered correct.

## Classes

**Rack** - Represents a server rack with temperature and cooling requirements

**CoolingUnit** - Represents a cooling unit that can cool racks

**DataCenter** - Contains racks and cooling units, runs the allocation algorithm