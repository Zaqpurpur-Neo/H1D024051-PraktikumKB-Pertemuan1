import pandas as pd
import matplotlib.pyplot as plt

students = {
    "Alice":   [85, 90, 78, 92, 88],
    "Bob":     [70, 65, 80, 75, 60],
    "Charlie": [95, 98, 100, 97, 99],
    "Diana":   [55, 60, 58, 62, 50],
    "Evan":    [72, 80, 76, 85, 79],
}

subjects = ["Matematika", "Fisika", "Kimia", "Biologi", "Bahasa"]

df = pd.DataFrame(students, index=subjects).T
df.columns = subjects
df["Rata-rata"] = df.mean(axis=1)
df["Total"]    = df[subjects].sum(axis=1)

def klasifikasi(nilai):
    if nilai >= 90:
        return "A"
    elif nilai >= 80:
        return "B"
    elif nilai >= 70:
        return "C"
    elif nilai >= 60:
        return "D"
    else:
        return "E"

df["Grade"] = df["Rata-rata"].apply(klasifikasi)

print("=" * 55)
print("       REKAP NILAI MAHASISWA")
print("=" * 55)

lulus  = []
remedi = []

for nama, row in df.iterrows():
    status = "LULUS" if row["Rata-rata"] >= 70 else "REMEDI"
    if row["Rata-rata"] >= 70:
        lulus.append(nama)
    else:
        remedi.append(nama)
    print(f"  {nama:<10} | Avg: {row['Rata-rata']:5.1f} | Grade: {row['Grade']} | {status}")

print("=" * 55)
print(f"\nTotal lulus : {len(lulus)}  → {', '.join(lulus)}")
print(f"Total remedi: {len(remedi)} → {', '.join(remedi) if remedi else '-'}")
print(f"\nNilai tertinggi: {df['Rata-rata'].max():.1f} ({df['Rata-rata'].idxmax()})")
print(f"Nilai terendah : {df['Rata-rata'].min():.1f} ({df['Rata-rata'].idxmin()})")
print(f"Rata-rata kelas: {df['Rata-rata'].mean():.1f}")

fig, axes = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle("Analisis Nilai Mahasiswa", fontsize=14, fontweight="bold")

colors = ["#2ecc71" if g in ("A","B","C") else "#e74c3c" for g in df["Grade"]]
axes[0].bar(df.index, df["Rata-rata"], color=colors, edgecolor="white", linewidth=0.8)
axes[0].axhline(70, color="orange", linestyle="--", label="Batas Lulus (70)")
axes[0].set_title("Rata-rata Nilai per Mahasiswa")
axes[0].set_ylabel("Nilai")
axes[0].set_ylim(0, 110)
axes[0].legend()
for i, (name, val) in enumerate(zip(df.index, df["Rata-rata"])):
    axes[0].text(i, val + 1.5, f"{val:.1f}", ha="center", fontsize=9)

for nama in df.index:
    axes[1].plot(subjects, df.loc[nama, subjects], marker="o", label=nama)
axes[1].set_title("Nilai per Mata Pelajaran")
axes[1].set_ylabel("Nilai")
axes[1].set_ylim(40, 110)
axes[1].legend(fontsize=8)
axes[1].tick_params(axis="x", rotation=15)

plt.tight_layout()
plt.savefig("hasil_nilai.png", dpi=150)
plt.show()
print("\nGrafik disimpan sebagai 'hasil_nilai.png'")
