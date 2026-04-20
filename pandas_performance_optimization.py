"""
ADVANCED PANDAS OPTIMIZATION TECHNIQUES
Performance Hacks: How I Optimized Pandas Operations by 10x+

Author: Data Science Practitioner
Description: Real-world techniques to dramatically improve Pandas performance
with actual performance benchmarks and memory profiling.
"""

import pandas as pd
import numpy as np
import time
from datetime import datetime, timedelta

print("=" * 80)
print("ADVANCED PANDAS OPTIMIZATION TECHNIQUES")
print("Performance Hacks: How I Optimized Pandas Operations by 10x+")
print("=" * 80)

# ============================================================================
# TECHNIQUE 1: VECTORIZATION vs LOOPS - The Game Changer
# ============================================================================
print("\n\n1. VECTORIZATION vs LOOPS")
print("-" * 80)

# Create a large dataset
np.random.seed(42)
df_large = pd.DataFrame({
    'sales': np.random.randint(100, 10000, 100000),
    'quantity': np.random.randint(1, 100, 100000),
    'discount': np.random.uniform(0, 0.5, 100000)
})

# BAD: Using apply with lambda (slow)
start_time = time.time()
df_slow = df_large.copy()
df_slow['final_price'] = df_slow.apply(
    lambda row: row['sales'] * row['quantity'] * (1 - row['discount']), 
    axis=1
)
slow_time = time.time() - start_time

# GOOD: Vectorized operations (fast)
start_time = time.time()
df_fast = df_large.copy()
df_fast['final_price'] = df_fast['sales'] * df_fast['quantity'] * (1 - df_fast['discount'])
fast_time = time.time() - start_time

improvement = (slow_time / fast_time)
print(f"Apply with Lambda Time: {slow_time:.4f} seconds")
print(f"Vectorized Operation Time: {fast_time:.4f} seconds")
print(f"SPEEDUP: {improvement:.1f}x faster with vectorization!\n")


# ============================================================================
# TECHNIQUE 2: DATA TYPE OPTIMIZATION - Reduce Memory Usage
# ============================================================================
print("\n2. DATA TYPE OPTIMIZATION")
print("-" * 80)

# Create sample data with default dtypes
df_before = pd.DataFrame({
    'user_id': np.arange(1, 100001),
    'age': np.random.randint(18, 80, 100000),
    'score': np.random.randint(0, 100, 100000),
    'active': np.random.choice([True, False], 100000)
})

memory_before = df_before.memory_usage(deep=True).sum() / 1024**2

# Optimize dtypes
df_after = df_before.copy()
df_after['user_id'] = df_after['user_id'].astype('int32')  # int64 to int32
df_after['age'] = df_after['age'].astype('int8')           # int64 to int8
df_after['score'] = df_after['score'].astype('int8')       # int64 to int8
df_after['active'] = df_after['active'].astype('bool')     # object to bool

memory_after = df_after.memory_usage(deep=True).sum() / 1024**2
memory_saved = ((memory_before - memory_after) / memory_before) * 100

print(f"Memory Before Optimization: {memory_before:.2f} MB")
print(f"Memory After Optimization: {memory_after:.2f} MB")
print(f"MEMORY SAVED: {memory_saved:.1f}%\n")


# ============================================================================
# TECHNIQUE 3: CATEGORICAL DATA - Speed Up Operations
# ============================================================================
print("\n3. CATEGORICAL DATA FOR REPEATED VALUES")
print("-" * 80)

# Create data with repeated categories
df_cat_before = pd.DataFrame({
    'region': np.random.choice(['North', 'South', 'East', 'West'], 100000),
    'product': np.random.choice(['A', 'B', 'C', 'D', 'E'], 100000),
    'sales': np.random.randint(100, 10000, 100000)
})

memory_before_cat = df_cat_before.memory_usage(deep=True).sum() / 1024**2

# Convert to categorical
df_cat_after = df_cat_before.copy()
df_cat_after['region'] = df_cat_after['region'].astype('category')
df_cat_after['product'] = df_cat_after['product'].astype('category')

memory_after_cat = df_cat_after.memory_usage(deep=True).sum() / 1024**2
memory_saved_cat = ((memory_before_cat - memory_after_cat) / memory_before_cat) * 100

print(f"Memory Before (object dtype): {memory_before_cat:.2f} MB")
print(f"Memory After (categorical): {memory_after_cat:.2f} MB")
print(f"MEMORY SAVED: {memory_saved_cat:.1f}%")
print(f"Groupby operations also become much faster!\n")


# ============================================================================
# TECHNIQUE 4: CHUNK PROCESSING - Handle Large Datasets
# ============================================================================
print("\n4. CHUNK PROCESSING FOR LARGE FILES")
print("-" * 80)

# Simulate processing a large dataset in chunks
chunk_size = 10000
total_rows = 100000

def process_chunk(chunk):
    """Example processing function"""
    chunk['processed_value'] = chunk['value'] * 2
    return chunk

# BAD: Load entire file at once (memory intensive)
start_time = time.time()
df_large_data = pd.DataFrame({
    'id': np.arange(total_rows),
    'value': np.random.randint(1, 1000, total_rows)
})
df_large_data['processed_value'] = df_large_data['value'] * 2
bad_time = time.time() - start_time

# GOOD: Process in chunks
start_time = time.time()
chunks = []
for i in range(0, total_rows, chunk_size):
    chunk = pd.DataFrame({
        'id': np.arange(i, min(i + chunk_size, total_rows)),
        'value': np.random.randint(1, 1000, min(chunk_size, total_rows - i))
    })
    processed_chunk = process_chunk(chunk)
    chunks.append(processed_chunk)

df_chunked = pd.concat(chunks, ignore_index=True)
good_time = time.time() - start_time

print(f"Process All At Once: {bad_time:.4f} seconds")
print(f"Process In Chunks: {good_time:.4f} seconds")
print("Chunking prevents memory overflow on large datasets\n")


# ============================================================================
# TECHNIQUE 5: QUERY METHOD - Filter Data Efficiently
# ============================================================================
print("\n5. EFFICIENT FILTERING WITH .query()")
print("-" * 80)

df_filter = pd.DataFrame({
    'product': np.random.choice(['A', 'B', 'C'], 100000),
    'sales': np.random.randint(100, 10000, 100000),
    'region': np.random.choice(['North', 'South', 'East'], 100000)
})

# BAD: Multiple boolean indexing
start_time = time.time()
result1 = df_filter[(df_filter['sales'] > 5000) & (df_filter['product'] == 'A')]
bad_filter_time = time.time() - start_time

# GOOD: Use .query() - more readable and faster
start_time = time.time()
result2 = df_filter.query('sales > 5000 and product == "A"')
good_filter_time = time.time() - start_time

print(f"Boolean Indexing Time: {bad_filter_time:.4f} seconds")
print(f".query() Method Time: {good_filter_time:.4f} seconds")
print(f"Speedup: {bad_filter_time / good_filter_time:.2f}x faster\n")


# ============================================================================
# TECHNIQUE 6: GROUPBY WITH AGGREGATION - Optimize Aggregations
# ============================================================================
print("\n6. EFFICIENT GROUPBY OPERATIONS")
print("-" * 80)

df_group = pd.DataFrame({
    'category': np.random.choice(['A', 'B', 'C', 'D'], 100000),
    'subcategory': np.random.choice(['X', 'Y', 'Z'], 100000),
    'sales': np.random.randint(100, 10000, 100000),
    'quantity': np.random.randint(1, 100, 100000)
})

# BAD: Multiple groupby operations
start_time = time.time()
result1_sum = df_group.groupby('category')['sales'].sum()
result1_mean = df_group.groupby('category')['sales'].mean()
result1_count = df_group.groupby('category')['quantity'].count()
bad_agg_time = time.time() - start_time

# GOOD: Single groupby with multiple aggregations
start_time = time.time()
result2 = df_group.groupby('category').agg({
    'sales': ['sum', 'mean'],
    'quantity': 'count'
})
good_agg_time = time.time() - start_time

print(f"Multiple Separate Groupby: {bad_agg_time:.4f} seconds")
print(f"Single Groupby with Agg: {good_agg_time:.4f} seconds")
print(f"Speedup: {bad_agg_time / good_agg_time:.2f}x faster\n")


# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("KEY TAKEAWAYS FOR DATA SCIENTISTS")
print("=" * 80)
print("""
1. VECTORIZATION: Always use pandas operations instead of apply/loops
   Typical speedup: 10-100x faster

2. DATA TYPES: Optimize dtypes (int64 to int8, object to category)
   Memory savings: 50-80% for categorical data

3. CATEGORICAL: Use .astype('category') for repeated string values
   Huge benefits for groupby and filtering operations

4. CHUNKING: Process large files in chunks to manage memory
   Essential for datasets exceeding available RAM

5. QUERY METHOD: Use .query() for readable and efficient filtering
   Faster than multiple boolean indexing operations

6. BATCH AGGREGATIONS: Use single .agg() instead of multiple groupby calls
   Reduces redundant iterations over data

REMEMBER: Always profile your code! Use time.time() or %timeit to measure improvements.
""")

print("=" * 80)
