# Multithreading Matrix Multiplication Assignment

## Objective
This project performs matrix multiplication using multithreading in Python and compares execution time for different numbers of threads. It also includes CPU usage observation using Windows Task Manager.

## Problem Statement
Multiply random matrices with a constant matrix using multithreading, generate the result table, execution time graph, and CPU usage screenshot according to the number of cores in the system.

## System Information
- Processor: AMD Ryzen 5 5625U with Radeon Graphics
- Physical Cores: 6
- Logical Processors: 12
- Programming Language: Python 3.11.7
- IDE Used: VS Code
- Operating System: Windows

## Note on Matrix Size
The original assignment mentions 5000 × 5000 matrices.  
In this implementation, **500 × 500 matrices** were used because of local hardware limitations and to ensure successful execution on the available system.  
The same multithreading logic can be extended to larger matrix sizes.

## Libraries Used
- NumPy
- Matplotlib
- threading
- time
- os
- csv

## How the Program Works
1. Two random matrices of size 500 × 500 are generated.
2. A result matrix is initialized.
3. The rows of the result matrix are divided among multiple threads.
4. Each thread computes matrix multiplication for its assigned rows.
5. The total execution time is measured for different thread counts.
6. The results are stored in a CSV file.
7. A graph is generated between number of threads and execution time.
8. CPU usage is monitored using Task Manager in logical processors view.

## Thread Counts Tested
The system has 6 physical CPU cores and 12 logical processors.
As per the assignment requirement (2 × number of cores), the program was tested up to 12 threads.
Thread counts used:

- 1
- 2
- 4
- 8
- 12

## Files in This Project
- `matrix_threads.py` → main Python program
- `results.csv` → execution time table
- `graph.png` → graph of execution time vs threads
- `screenshots/cpu_usage.png` → CPU usage screenshot
- `README.md` → project documentation

## Output
The program generates:
- A CSV table containing thread count and execution time
- A graph showing performance for different numbers of threads
- A CPU usage screenshot showing logical processor activity

## Important Observation
Although multithreading is implemented, Python may not always show ideal speedup for CPU-bound tasks because of the **Global Interpreter Lock (GIL)**.  
Still, the project demonstrates task division, thread creation, synchronization, and performance comparison.

## How to Run
Open terminal in the project folder and run:

```bash
python matrix_threads.py

```
## Conclusion
This project demonstrates matrix multiplication using multithreading and analyzes the effect of thread count on execution time and CPU usage. It also shows how computational work can be divided among threads for parallel-style execution.