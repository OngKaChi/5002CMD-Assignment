import threading
import time

# --- Factorial Function ---
def factorial(n: int) -> int:
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# --- Thread Worker Function ---
def compute_factorial(n: int):
    factorial(n)  # perform the calculation only

# --- Multithreading Test ---
def MultiThreaded(rounds: int = 10):
    print("\n=============== MULTITHREADING TEST ===============")
    numbers = [50, 100, 200]
    times = []

    for r in range(1, rounds + 1):
        threads = []

        # Record t1 (start time)
        t1 = time.time_ns()

        # Create and start threads
        for n in numbers:
            t = threading.Thread(target=compute_factorial, args=(n,))
            threads.append(t)
            t.start()

        # Wait for all threads to finish
        for t in threads:
            t.join()

        # Record t2 (end time)
        t2 = time.time_ns()
        T = t2 - t1
        times.append(T)
        print(f"Round {r}: Time Taken (T = t2 - t1) = {T} ns")

    avg_time = sum(times) / len(times)
    print(f"\nAverage Time Taken (Multithreading): {avg_time:.2f} ns")
    print("===================================================\n")
    return avg_time
