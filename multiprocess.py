import time
import threading
import multiprocessing

test_sizes = [850, 1000, 1360, 5800, 8750]
worker_count = 8 

def matrix_simulation(row_chunk, column_size):
    data = []
    for i in row_chunk:
        row_sum = 0
        for j in range(column_size): 
            row_sum += (i * j) + (i + j)
        data.append(row_sum)
    return sum(data)

def thread_worker(data_chunk, full_size, result_list, index):
    answer = matrix_simulation(data_chunk, full_size)
    result_list[index] = answer

def process_worker(data_chunk, full_size, result_list, index):
    answer = matrix_simulation(data_chunk, full_size)
    result_list[index] = answer

def start_tests():
    for size in test_sizes:
        print(f"\n>>>> Testing Matrix Size: {size} x {size} <<<< ")
        
        all_rows = list(range(size))
        chunk_size = size // worker_count
        
        chunks = []
        for i in range(worker_count):
            start = i * chunk_size
            end = (i + 1) * chunk_size if i != worker_count - 1 else size
            chunks.append(all_rows[start:end])

        t_results = [0] * worker_count 
        thread_list = []
        
        start_t_time = time.time()
        
        for index in range(worker_count):
            t = threading.Thread(target=thread_worker, args=(chunks[index], size, t_results, index))
            thread_list.append(t)
            t.start()
            
        for t in thread_list:
            t.join()
            
        end_t_time = time.time()
        t_duration = round(end_t_time - start_t_time, 4)
        print(" Thread duration:", t_duration, "seconds")

        manager = multiprocessing.Manager()
        p_results = manager.list([0] * worker_count)
        process_list = []
        
        start_p_time = time.time()
        
        for index in range(worker_count):
            p = multiprocessing.Process(target=process_worker, args=(chunks[index], size, p_results, index))
            process_list.append(p)
            p.start()
            
        for p in process_list:
            p.join()
            
        end_p_time = time.time()
        p_duration = round(end_p_time - start_p_time, 4)
        print(" Process duration:", p_duration, "seconds")
        
        if p_duration < t_duration:
            print(" ---> WINNER: MULTIPROCESSING")
        else:
            print(" ---> WINNER: THREADING")

if __name__ == "__main__":
    print("Scenario 2: Finding the Break-even Point:\n")
    start_tests()