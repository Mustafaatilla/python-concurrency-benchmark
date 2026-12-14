# Python Concurrency Benchmark: Threading vs. Multiprocessing

Course project for **CENG 2034 Operating Systems**, Muğla Sıtkı Koçman University (Spring 2026).

The project measures how Python's **Global Interpreter Lock (GIL)** and the cost of starting
OS processes affect `threading` and `multiprocessing` under I/O-bound and CPU-bound workloads
on Windows. The main goal is to find the **break-even point**: the workload size at which
multiprocessing becomes faster than threading.

## Experiments

### Scenario 1: I/O-bound simulation (`threads.py`)
- 50 tasks, each waiting `time.sleep(0.1)` to simulate an I/O delay.
- Compared: sequential execution, 5 threads and 5 processes.
- Threads share a counter protected by `threading.Lock()`; processes share a
  `multiprocessing.Value`, because processes do not share memory.

### Scenario 2: CPU-bound break-even point (`multiprocess.py`)
- A nested-loop arithmetic workload over an N × N grid, for
  N ∈ {850, 1000, 1360, 5800, 8750}.
- Rows are split into 8 chunks and processed by 8 threads or 8 processes.
- Process results are collected through a `multiprocessing.Manager` list.

## Results

Test machine: AMD Ryzen 7 7840HS (8 cores), 16 GB RAM, Windows 11 Pro.

**Scenario 1: I/O-bound (50 tasks × 0.1 s)**

| Method | Time (s) |
|---|---|
| Sequential | 5.0177 |
| Threading (5 threads) | 1.0058 |
| Multiprocessing (5 processes) | 1.0869 |

**Scenario 2: CPU-bound**

| N | Threading (s) | Multiprocessing (s) | Faster |
|---|---|---|---|
| 850 | 0.0664 | 0.1630 | Threading |
| 1,000 | 0.1071 | 0.1713 | Threading |
| 1,360 | 0.1904 | 0.1672 | **Multiprocessing** |
| 5,800 | 2.7952 | 0.4748 | Multiprocessing |
| 8,750 | 6.4733 | 1.2221 | Multiprocessing |

## Key findings
- **I/O-bound work:** threading cut runtime about 5× (5.02 s → 1.01 s). A thread that is
  waiting releases the GIL, so the other threads can run in the meantime.
- **CPU-bound work:** the GIL lets only one thread execute Python code at a time, so threads
  cannot use multiple cores. Processes can, but each one has a start-up and communication cost.
- **Break-even point at N = 1,360:** below it, process overhead dominates and threading wins;
  above it, multiprocessing wins, reaching **5.3× faster** at N = 8,750 (1.22 s vs. 6.47 s).

## How to run
Python 3, standard library only.

```bash
python threads.py        # Scenario 1
python multiprocess.py   # Scenario 2
```

Timings depend on the machine, the operating system and the other programs running, so your
numbers will differ; the overall pattern should be the same.
