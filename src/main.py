def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    kiri = merge_sort(arr[:mid])
    kanan = merge_sort(arr[mid:])

    hasil, i, j = [], 0, 0
    while i < len(kiri) and j < len(kanan):
        if str(kiri[i]["name"]).strip().lower() <= str(kanan[j]["name"]).strip().lower():
            hasil.append(kiri[i])
            i += 1
        else:
            hasil.append(kanan[j])
            j += 1
    return hasil + kiri[i:] + kanan[j:]

import os
import time
import pandas as pd
from strategies import LinearSearch, BinarySearch, ShowroomContext
from sorting import merge_sort
from benchmark import jalankan_benchmark


def load_data():
    df = pd.read_csv(os.path.join("data", "CAR DETAILS FROM CAR DEKHO.csv"))
    df = df[["name", "year", "selling_price", "fuel", "transmission"]].dropna(subset=["name"])
    df = df.drop_duplicates(subset=["name"]).fillna("-")
    return df.to_dict(orient="records")


if __name__ == "__main__":
    data_mentah = load_data()
    data_urut = merge_sort(data_mentah)
    linear, binary = LinearSearch(), BinarySearch()
    ctx = ShowroomContext(linear)

    while True:
        print("\n=== SHOWROOM MOBIL BEKAS (CARDEKHO) ===")
        print("1. Cari Mobil - Linear Search (Iteratif)")
        print("2. Cari Mobil - Binary Search (Rekursif)")
        print("3. Jalankan Benchmark & Buat Grafik")
        print("0. Keluar")
        pilih = input("Pilih menu (0-3): ").strip()

        if pilih == "0":
            break
        elif pilih == "3":
            jalankan_benchmark(data_mentah)
        elif pilih in ("1", "2"):
            ctx.set_strategy(linear if pilih == "1" else binary)
            dataset = data_mentah if pilih == "1" else data_urut
            cari_nama = input("Masukkan nama mobil: ")

            t0 = time.perf_counter()
            mobil, langkah = ctx.cari(dataset, cari_nama)
            waktu_ms = (time.perf_counter() - t0) * 1000

            print(f"\nLangkah: {langkah} perbandingan | Waktu: {waktu_ms:.5f} ms")
            if mobil:
                print(f"Ditemukan: {mobil['name']} ({mobil['year']}) - Rp{mobil['selling_price']} | {mobil['fuel']}, {mobil['transmission']}")
            else:
                print("Mobil tidak ditemukan.")
        else:
            print("Pilihan tidak valid.")