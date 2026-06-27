import threading
import time


# 2. Factorial Calculation Function
def calculate_factorial(n):
    # Big-O: O(n) where n is the number provided.
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


# Wrapper for threading
def thread_task(n):
    calculate_factorial(n)


# 3. Multithreading execution
def run_with_multithreading():
    tasks = [50, 100, 200]
    threads = []

    # Record start time (t1) of the first thread executing
    t1 = time.perf_counter_ns()

    for num in tasks:
        thread = threading.Thread(target=thread_task, args=(num,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    # Record end time (t2) when all threads finish
    t2 = time.perf_counter_ns()

    total_time = t2 - t1
    return total_time


# 4. Sequential execution (Without multithreading)
def run_without_multithreading():
    tasks = [50, 100, 200]

    t1 = time.perf_counter_ns()

    for num in tasks:
        calculate_factorial(num)

    t2 = time.perf_counter_ns()

    total_time = t2 - t1
    return total_time


def main():
    rounds = 10

    print(f"{'Round':<10} | {'Multithreading (ns)':<25} | {'Single-thread (ns)':<25}")
    print("-" * 65)

    total_multi_time = 0
    total_single_time = 0

    for i in range(1, rounds + 1):
        time_multi = run_with_multithreading()
        time_single = run_without_multithreading()

        total_multi_time += time_multi
        total_single_time += time_single

        print(f"{i:<10} | {time_multi:<25} | {time_single:<25}")

    avg_multi = total_multi_time / rounds
    avg_single = total_single_time / rounds

    print("-" * 65)
    print(f"{'Average':<10} | {avg_multi:<25.2f} | {avg_single:<25.2f}")


if __name__ == "__main__":
    main()