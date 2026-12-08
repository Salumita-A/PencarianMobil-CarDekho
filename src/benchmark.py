import os
import time
import matplotlib.pyplot as plt
from strategies import LinearSearch, BinarySearch, ShowroomContext
from sorting import merge_sort


def ukur_waktu(context, data, target, ulang=200):
    total, langkah = 0.0, 0
    for _ in range(ulang):
        t0 = time.perf_counter()
        _, langkah = context.cari(data, target)
        total += time.perf_counter() - t0
    return (total / ulang) * 1000, langkah


def jalankan_benchmark(full_data):
    ukuran_n = [100, 250, 500, 750, 1000, 1400]
    linear, binary = LinearSearch(), BinarySearch()
    ctx = ShowroomContext(linear)

    hasil = {k: [] for k in ["n", "lin_best", "lin_avg", "lin_worst", "bin_best", "bin_avg", "bin_worst"]}
    hasil["n"] = ukuran_n

    print(f"\n{'n':>6} | {'Skenario':<12} | {'Linear (ms)':>12} | {'Step':>5} | {'Binary (ms)':>12} | {'Step':>5}")
    print("-" * 65)

    for n in ukuran_n:
        raw = full_data[:n]
        urut = merge_sort(raw)

        # Target Best, Average, Worst Case
        t_best_lin, t_best_bin = raw[0]["name"], urut[(n - 1) // 2]["name"]
        t_avg_lin, t_avg_bin = raw[n // 2]["name"], urut[n // 4]["name"]
        t_worst = "ZZZ_MOBIL_TIDAK_ADA"

        ctx.set_strategy(linear)
        lb, slb = ukur_waktu(ctx, raw, t_best_lin, 150)
        la, sla = ukur_waktu(ctx, raw, t_avg_lin, 100)
        lw, slw = ukur_waktu(ctx, raw, t_worst, 100)

        ctx.set_strategy(binary)
        bb, sbb = ukur_waktu(ctx, urut, t_best_bin, 400)
        ba, sba = ukur_waktu(ctx, urut, t_avg_bin, 400)
        bw, sbw = ukur_waktu(ctx, urut, t_worst, 400)

        for k, v in [
            ("lin_best", lb), ("lin_avg", la), ("lin_worst", lw),
            ("bin_best", bb), ("bin_avg", ba), ("bin_worst", bw),
        ]:
            hasil[k].append(v)

        print(f"{n:>6} | {'Best Case':<12} | {lb:>12.5f} | {slb:>5} | {bb:>12.5f} | {sbb:>5}")
        print(f"{n:>6} | {'Average Case':<12} | {la:>12.5f} | {sla:>5} | {ba:>12.5f} | {sba:>5}")
        print(f"{n:>6} | {'Worst Case':<12} | {lw:>12.5f} | {slw:>5} | {bw:>12.5f} | {sbw:>5}")
        print("-" * 65)

    os.makedirs("screenshots", exist_ok=True)
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
    for ax, (judul, k_lin, k_bin) in zip(axes, [
        ("Best Case", "lin_best", "bin_best"),
        ("Average Case", "lin_avg", "bin_avg"),
        ("Worst Case", "lin_worst", "bin_worst"),
    ]):
        ax.plot(ukuran_n, hasil[k_lin], "o-r", label="Linear Search (Iteratif)")
        ax.plot(ukuran_n, hasil[k_bin], "s-b", label="Binary Search (Rekursif)")
        ax.set_title(judul)
        ax.set_xlabel("Ukuran Data (n)")
        ax.set_ylabel("Waktu (ms)")
        ax.grid(True, linestyle="--", alpha=0.5)
        ax.legend()

    plt.tight_layout()
    plt.savefig("screenshots/grafik_running_time.png", dpi=300)
    print("Grafik tersimpan di: screenshots/grafik_running_time.png")
    plt.show()