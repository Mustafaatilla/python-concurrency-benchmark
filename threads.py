import time
import threading
import multiprocessing

total_tasks = 50 
num_workers = 5 
tasks_per_worker = total_tasks // num_workers 
sleep_time = 0.1 

def run_sequential():
    counter = 0
    start_time = time.time()
    
    for i in range(total_tasks):
        time.sleep(sleep_time)
        counter += 1
        
    end_time = time.time()

    print("Sequential execution time:", round(end_time - start_time, 4), "seconds")

def thread_worker(task_count, shared_counter, my_lock):
    for i in range(task_count):
        time.sleep(sleep_time)
        
        my_lock.acquire()
        shared_counter[0] = shared_counter[0] + 1
        my_lock.release()

def run_threading():
    counter_list = [0]
    thread_lock = threading.Lock()
    threads = []
    
    start_time = time.time()
    
    for k in range(num_workers):
        t = threading.Thread(target=thread_worker, args=(tasks_per_worker, counter_list, thread_lock))
        threads.append(t)
        t.start()
        
    for t in threads:
        t.join() 
        
    end_time = time.time()
    print("Multi-threading execution time:", round(end_time - start_time, 4), "seconds")

def process_worker(task_count, shared_val):
    for j in range(task_count):
        time.sleep(sleep_time)
        
        with shared_val.get_lock():
            shared_val.value += 1

def run_multiprocessing():
    process_counter = multiprocessing.Value('i', 0)
    processes = []
    
    start_time = time.time()
    
    for x in range(num_workers):
        p = multiprocessing.Process(target=process_worker, args=(tasks_per_worker, process_counter))
        processes.append(p)
        p.start()
        
    for p in processes:
        p.join()
        
    end_time = time.time()
    print("Multi-processing execution time:", round(end_time - start_time, 4), "seconds")

if __name__ == "__main__":
    print("--- Scenario 1: The I/O Simulation ---")
    run_sequential()
    run_threading()
    run_multiprocessing()