import random
import time
import numpy as np
import sys
import sys
from sorting_algos import quick_sort, heap_sort, merge_sort

# Set recursion limit higher just in case
sys.setrecursionlimit(2000000)

def generate_datasets():
    print("Generating datasets...")
    datasets = {}
    
    # 1. 1 million floats, ascending
    datasets['Float Ascending'] = np.sort(np.random.rand(1000000)).tolist()
    
    # 2. 1 million floats, descending
    datasets['Float Descending'] = np.sort(np.random.rand(1000000))[::-1].tolist()
    
    # 3-5. 3 random arrays: 1 million floats
    for i in range(1, 4):
        datasets[f'Float Random {i}'] = np.random.rand(1000000).tolist()
        
    # 6-10. 5 random arrays: 1 million integers
    for i in range(1, 6):
        datasets[f'Int Random {i}'] = np.random.randint(0, 1000000, 1000000).tolist()
        
    print("Datasets generated successfully.\n")
    return datasets

def benchmark(name, sort_func, data):
    # Copy data to ensure inplace sorts don't affect other tests
    data_copy = data.copy()
    
    start_time = time.perf_counter()
    try:
        sort_func(data_copy)
    except RecursionError:
        print(f"RecursionError for {name}")
        return float('inf')
    except Exception as e:
        print(f"Error in {name}: {e}")
        return float('inf')
    end_time = time.perf_counter()
    
    return end_time - start_time

def run_benchmarks():
    # Set random seeds for reproducibility
    np.random.seed(42)

    datasets = generate_datasets()
    
    algorithms = {
        'QuickSort': quick_sort,
        'HeapSort': heap_sort,
        'MergeSort': merge_sort,
        'NumPy Sort': np.sort
    }
    
    print(f"{'Dataset':<20} | {'Algorithm':<12} | {'Time (s)':<10}")
    print("-" * 50)
    
    results = []

    for data_name, data in datasets.items():
        for algo_name, algo_func in algorithms.items():
            print(f"Running {algo_name} on {data_name}...", end='\r')
            
            # Special handling for numpy sort to ensure it works on list input for fair comparison if needed, 
            # but usually we pass the list and let it convert or pass a numpy array.
            # Here we follow the requirement to call "functions". 
            # For numpy, np.sort returns a copy, so we don't need to manually copy if we pass the list, 
            # but to be consistent with benchmark function signature:
            
            if algo_name == 'NumPy Sort':
                start_time = time.perf_counter()
                _ = algo_func(data) # np.sort accepts list
                duration = time.perf_counter() - start_time
            else:
                duration = benchmark(algo_name, algo_func, data)
            
            print(f"{data_name:<20} | {algo_name:<12} | {duration:<10.4f}")
            results.append((data_name, algo_name, duration))

    return results

if __name__ == "__main__":
    run_benchmarks()
