import matplotlib.pyplot as plt
import numpy as np
import os
from benchmark import run_benchmarks

def process_benchmark_data(results):
    # results is a list of tuples: (dataset_name, algo_name, duration)
    # We need to transform this into the format used by the plotting functions:
    # data = [("Dataset Name", time_qs, time_hs, time_ms, time_np), ...]
    
    datasets = sorted(list(set(r[0] for r in results)))
    data_map = {d: {} for d in datasets}
    
    for d, algo, time in results:
        # Convert seconds to milliseconds
        data_map[d][algo] = time * 1000
        
    data = []
    # Order algorithms as in the original columns: QuickSort, HeapSort, MergeSort, NumPy Sort
    algo_order = ["QuickSort", "HeapSort", "MergeSort", "NumPy Sort"]
    
    for d in datasets:
        row = [d]
        for algo in algo_order:
            row.append(data_map[d].get(algo, 0.0))
        data.append(tuple(row))
        
    data.sort(key=lambda x: x[0])
    
    return data

def generate_table_png(data, columns):
    print("Generating table.png...")
    fig, ax = plt.subplots(figsize=(12, 6)) 
    ax.axis('tight')
    ax.axis('off')
    
    # Format data for table: keep dataset name (index 0) as is, format numbers to 2 decimals
    formatted_data = []
    for row in data:
        new_row = [row[0]] + [f"{x:.2f}" for x in row[1:]]
        formatted_data.append(new_row)

    table_data = [columns] + formatted_data
    table = plt.table(cellText=table_data, colLabels=None, loc='center', cellLoc='center')
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 1.5)
    
    for k, cell in table._cells.items():
        if k[0] == 0:
            cell.set_text_props(weight='bold', color='white')
            cell.set_facecolor('#40466e')
    
    plt.title("Bảng thời gian thực hiện thuật toán (đơn vị: ms)", fontsize=16, weight='bold', pad=20)
    plt.savefig("table.png", bbox_inches='tight', dpi=300)
    plt.close()

def generate_chart_comparison_png(datasets, qs_times, hs_times, ms_times, np_times):
    print("Generating chart_comparison.png...")
    fig, ax = plt.subplots(figsize=(14, 8))
    x = np.arange(len(datasets))
    width = 0.2
    
    ax.bar(x - 1.5*width, qs_times, width, label='QuickSort', color='#3498db')
    ax.bar(x - 0.5*width, hs_times, width, label='HeapSort', color='#e74c3c')
    ax.bar(x + 0.5*width, ms_times, width, label='MergeSort', color='#2ecc71')
    ax.bar(x + 1.5*width, np_times, width, label='NumPy Sort', color='#9b59b6')
    
    ax.set_ylabel('Thời gian (ms)')
    ax.set_title('So sánh thời gian thực hiện theo tập dữ liệu')
    ax.set_xticks(x)
    ax.set_xticklabels(datasets, rotation=45, ha='right')
    ax.legend()
    ax.grid(axis='y', linestyle='--', alpha=0.7)
    
    plt.tight_layout()
    plt.savefig("chart_comparison.png", dpi=300)
    plt.close()

def generate_chart_average_png(qs_times, hs_times, ms_times, np_times):
    print("Generating chart_average.png...")
    
    avg_qs = np.mean(qs_times)
    avg_hs = np.mean(hs_times)
    avg_ms = np.mean(ms_times)
    avg_np = np.mean(np_times)
    
    algos = ['QuickSort', 'HeapSort', 'MergeSort', 'NumPy Sort']
    avgs = [avg_qs, avg_hs, avg_ms, avg_np]
    colors = ['#3498db', '#e74c3c', '#2ecc71', '#9b59b6']
    
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(algos, avgs, color=colors)
    
    ax.set_ylabel('Thời gian trung bình (ms)')
    ax.set_title('Thời gian thực hiện trung bình trên tất cả tập dữ liệu')
    ax.grid(axis='y', linestyle='--', alpha=0.7)
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax.annotate(f'{height:.2f}',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3),  # 3 points vertical offset
                    textcoords="offset points",
                    ha='center', va='bottom')

    plt.tight_layout()
    plt.savefig("chart_average.png", dpi=300)
    plt.close()

if __name__ == "__main__":
    print("Running benchmarks to gather data...")
    raw_results = run_benchmarks()
    # Process data (converts to ms)
    data = process_benchmark_data(raw_results)
    
    # Columns for the table. User asked to keep "dataset name"?? 
    # "except dataset name for table". I will interpret "Dataset" header as part of the structure,
    # but the content of the dataset column is English.
    # I will translate headers to be consistent with the Vietnamese title.
    columns = ["Dataset", "QuickSort", "HeapSort", "MergeSort", "NumPy Sort"]
    
    datasets = [x[0] for x in data]
    qs_times = [x[1] for x in data]
    hs_times = [x[2] for x in data]
    ms_times = [x[3] for x in data]
    np_times = [x[4] for x in data]
    
    generate_table_png(data, columns)
    generate_chart_comparison_png(datasets, qs_times, hs_times, ms_times, np_times)
    generate_chart_average_png(qs_times, hs_times, ms_times, np_times)
    print("All charts generated successfully with live data.")
