# =========================================
# LATIHAN 4B - NESTED LOOP (O(n^2))
# =========================================

data = [1, 3, 5, 7, 9]
count = 0

for i in data:
    for j in data:
        count += 1
        
        # tampilkan sebagian proses saja
        if count <= 10:
            print(f"Langkah ke-{count} ({i}, {j})")

print("...")
print("Jumlah langkah:", count)