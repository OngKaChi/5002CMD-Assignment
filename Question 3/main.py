from MultiThreading import MultiThreaded
from Sequential import Sequential

def main():
    print("===================================================")
    print("This program compares factorial calculation using:")
    print("1. Multithreading (Concurrent Execution)")
    print("2. Sequential (Single Thread Execution)")
    print("===================================================")

    avg_mt = MultiThreaded()
    avg_seq = Sequential()

    # --- Summary comparison ---
    print("================= PERFORMANCE SUMMARY =================")
    print(f"Average Time (Multithreading): {avg_mt:.2f} ns")
    print(f"Average Time (Sequential):     {avg_seq:.2f} ns")

    if avg_mt < avg_seq:
        print("→ Multithreading performed faster.")
    elif avg_mt > avg_seq:
        print("→ Sequential execution performed faster (expected for CPU-bound tasks).")
    else:
        print("→ Both performed equally.")
    print("=======================================================")

if __name__ == "__main__":
    main()
