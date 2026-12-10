"""Đo bộ nhớ đỉnh (tracemalloc) của workload trên SlowEditor và FastEditor."""
import tracemalloc
from soan_van_ban import SlowEditor, FastEditor, workload


def measure_peak_memory(cls, n):
    """Trả về bộ nhớ đỉnh (KB) khi chạy workload(cls, n)."""
    tracemalloc.start()
    workload(cls, n)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak / 1024


def main():
    print("n | SlowEditor peak (KB) | FastEditor peak (KB)")
    for n in (1000, 2000):
        mem_old = measure_peak_memory(SlowEditor, n)
        mem_new = measure_peak_memory(FastEditor, n)
        print(f"{n} | {mem_old:.1f} | {mem_new:.1f}")


if __name__ == "__main__":
    main()
