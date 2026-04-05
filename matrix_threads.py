import numpy as np
import time
import threading
import matplotlib.pyplot as plt
import os
import csv

# MULTITHREADING MATRIX MULTIPLICATION ASSIGNMENT
# We are using 500x500 instead of 5000x5000
MATRIX_SIZE = 500
THREAD_COUNTS = [1, 2, 4, 8, 12]

# Get system core information
MAX_CORES = os.cpu_count()
print(f"Total logical processors available: {MAX_CORES}")

# Create two random matrices
A = np.random.randint(1, 10, (MATRIX_SIZE, MATRIX_SIZE))
B = np.random.randint(1, 10, (MATRIX_SIZE, MATRIX_SIZE))
print("Matrix A shape:", A.shape)
print("Matrix B shape:", B.shape)
result = np.zeros((MATRIX_SIZE, MATRIX_SIZE), dtype=int)


def multiply_rows(start_row, end_row):
    global result
    for i in range(start_row, end_row):
        for j in range(MATRIX_SIZE):
            total = 0
            for k in range(MATRIX_SIZE):
                total += A[i][k] * B[k][j]
            result[i][j] = total


def run_with_threads(num_threads):
    global result
    result = np.zeros((MATRIX_SIZE, MATRIX_SIZE), dtype=int)

    threads = []
    rows_per_thread = MATRIX_SIZE // num_threads

    start_time = time.time()

    for t in range(num_threads):
        start_row = t * rows_per_thread

        if t == num_threads - 1:
            end_row = MATRIX_SIZE
        else:
            end_row = start_row + rows_per_thread

        thread = threading.Thread(target=multiply_rows, args=(start_row, end_row))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    end_time = time.time()
    return end_time - start_time


def save_results_csv(thread_counts, times, filename="results.csv"):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Threads", "Execution_Time_Seconds"])
        for tc, t in zip(thread_counts, times):
            writer.writerow([tc, round(t, 4)])


def plot_graph(thread_counts, times, filename="graph.png"):
    plt.figure(figsize=(8, 5))
    plt.plot(thread_counts, times, marker='o')
    plt.title("Execution Time vs Number of Threads")
    plt.xlabel("Number of Threads")
    plt.ylabel("Execution Time (seconds)")
    plt.xticks(thread_counts)
    plt.grid(True)
    plt.savefig(filename)
    plt.show()


def main():
    times = []

    print("\nRunning matrix multiplication experiments...\n")

    for tc in THREAD_COUNTS:
        print(f"Running with {tc} thread(s)...")
        exec_time = run_with_threads(tc)
        times.append(exec_time)
        print(f"Execution time with {tc} thread(s): {exec_time:.4f} seconds\n")

    save_results_csv(THREAD_COUNTS, times)
    print("Results saved to results.csv")

    plot_graph(THREAD_COUNTS, times)
    print("Graph saved to graph.png")


if __name__ == "__main__":
    main()