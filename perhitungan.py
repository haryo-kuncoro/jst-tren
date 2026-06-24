import pandas as pd
import numpy as np
import json
import time
import warnings

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

warnings.filterwarnings("ignore")

# ==========================================
# FILE OUTPUT
# ==========================================

PROGRESS_FILE = "hasil/progress.json"
RESULT_FILE = "hasil/result.json"
LOSS_FILE = "hasil/loss.json"
LOG_FILE = "hasil/training_log.txt"

# ==========================================
# HELPER
# ==========================================

def progress(percent, status):

    with open(PROGRESS_FILE, "w", encoding="utf8") as f:

        json.dump({
            "progress": percent,
            "status": status
        }, f)


def write_log(text):

    with open(LOG_FILE, "a", encoding="utf8") as f:

        f.write(text + "\n")


# ==========================================
# RESET FILE
# ==========================================

open(LOG_FILE, "w", encoding="utf8").close()

with open(LOSS_FILE, "w") as f:
    json.dump([], f)

# ==========================================
# MULAI
# ==========================================

progress(1, "Membaca Dataset")

write_log("=" * 60)
write_log("ANALISIS TREN PENJUALAN MENGGUNAKAN")
write_log("ARTIFICIAL NEURAL NETWORK BACKPROPAGATION")
write_log("Tanggal proses : " + time.strftime("%d-%m-%Y %H:%M:%S"))
write_log("=" * 60)
write_log("")

# ==========================================
# BACA EXCEL
# ==========================================

df = pd.read_excel(
    "uploads/data.xlsx"
)

write_log(f"Jumlah Data : {len(df)}")

progress(5, "Membersihkan Data")

# ==========================================
# MEMBERSIHKAN DATA
# ==========================================

df["pendapatan"] = (
    df["Total Pendapatan (Rp)"]
    .astype(str)
    .str.replace(".", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.replace("`", "", regex=False)
)

df["pendapatan"] = pd.to_numeric(
    df["pendapatan"],
    errors="coerce"
)

df["Harga Produk (Rp)"] = pd.to_numeric(
    df["Harga Produk (Rp)"],
    errors="coerce"
)

df["Jumlah Produk Terjual"] = pd.to_numeric(
    df["Jumlah Produk Terjual"],
    errors="coerce"
)

missing = df.isnull().sum().sum()

write_log(f"Missing Value : {missing}")

df = df.dropna()

write_log(f"Data Setelah Cleaning : {len(df)}")

# ==========================================
# LABEL TREN
# ==========================================

progress(10, "Membuat Label Tren")

write_log("")
write_log("Membuat Label Tren")
write_log("-" * 50)

df["growth"] = (
    df["pendapatan"]
    .pct_change()
    .shift(-1)
)

def create_label(x):

    if pd.isna(x):
        return np.nan

    if x > 0.05:
        return 2      # Naik

    elif x < -0.05:
        return 0      # Turun

    return 1          # Stabil

df["target"] = df["growth"].apply(
    create_label
)

df = df.dropna()

write_log("0 = Turun")
write_log("1 = Stabil")
write_log("2 = Naik")

# ==========================================
# FEATURE
# ==========================================

progress(15, "Menyiapkan Data")

X = df[
[
    "Jumlah Produk Terjual",
    "Harga Produk (Rp)",
    "pendapatan"
]
]

y = df["target"]

write_log("")
write_log("Feature Digunakan:")
write_log("- Jumlah Produk Terjual")
write_log("- Harga Produk")
write_log("- Pendapatan")

# ==========================================
# NORMALISASI
# ==========================================

progress(18, "Normalisasi Data")

write_log("")
write_log("=" * 60)
write_log("NORMALISASI DATA")
write_log("=" * 60)

write_log("Metode : MinMaxScaler")
write_log("Rumus  : (x-min)/(max-min)")
write_log("")

# ------------------------------
# DATA ASLI
# ------------------------------

write_log("DATA SEBELUM NORMALISASI")
write_log("-" * 60)

write_log(
    X.head(10).to_string()
)

write_log("")

# ------------------------------
# MIN MAX
# ------------------------------

write_log("NILAI MINIMUM DAN MAXIMUM")
write_log("-" * 60)

for col in X.columns:

    write_log(f"{col}")

    write_log(
        f"   Min = {X[col].min()}"
    )

    write_log(
        f"   Max = {X[col].max()}"
    )

    write_log("")

# ------------------------------
# CONTOH PERHITUNGAN
# ------------------------------

write_log("")
write_log("CONTOH PERHITUNGAN NORMALISASI")
write_log("-" * 60)

for i in range(min(5, len(X))):

    write_log("")
    write_log(f"DATA KE-{i+1}")

    for col in X.columns:

        nilai = float(
            X.iloc[i][col]
        )

        minimum = float(
            X[col].min()
        )

        maksimum = float(
            X[col].max()
        )

        hasil_normalisasi = (
            (nilai - minimum)
            /
            (maksimum - minimum)
        )

        write_log(f"{col}")

        write_log(
            f"({nilai} - {minimum}) / ({maksimum} - {minimum})"
        )

        write_log(
            f"= {hasil_normalisasi:.6f}"
        )

        write_log("")

# ------------------------------
# NORMALISASI SKLEARN
# ------------------------------

scaler = MinMaxScaler()

X_scaled = scaler.fit_transform(X)

df_norm = pd.DataFrame(
    X_scaled,
    columns=X.columns
)

# ------------------------------
# HASIL NORMALISASI
# ------------------------------

write_log("")
write_log("HASIL NORMALISASI")
write_log("-" * 60)

write_log(
    df_norm
    .head(10)
    .round(6)
    .to_string()
)

write_log("")

write_log("DATA YANG MASUK KE ANN")
write_log("-" * 60)

write_log(
    df_norm
    .head(10)
    .round(6)
    .to_string()
)

X = X_scaled

# ==========================================
# SPLIT DATA
# ==========================================

progress(20, "Membagi Training dan Testing")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

write_log("")
write_log(f"Training Data : {len(X_train)}")
write_log(f"Testing Data  : {len(X_test)}")
write_log("")
write_log("X_train :")
write_log(f"{X_train}")
    
write_log("")
write_log("y_train :")
write_log(f"{y_train}")

write_log("")
write_log("X_test :")
write_log(f"{X_test}")

write_log("")
write_log("y_test :")
write_log(f"{y_test}")

# ==========================================
# ANN
# ==========================================

progress(25, "Membangun Neural Network")

write_log("")
write_log("=" * 60)
write_log("ARSITEKTUR NEURAL NETWORK")
write_log("=" * 60)

write_log("Input Layer    : 3 Neuron")
write_log("Hidden Layer 1 : 16 Neuron")
write_log("Hidden Layer 2 : 8 Neuron")
write_log("Output Layer   : 3 Neuron")
write_log("Jumlah Epoch   : 1000")

write_log("")
write_log("Fungsi Aktivasi : ReLU")
write_log("ReLU adalah fungsi aktivasi yang mengubah semua nilai negatif menjadi 0 dan membiarkan nilai positif tetap sama.")
write_log("Rumus ReLU : f(x) = max(0, x)")

# ==========================================
# TRAINING
# ==========================================

write_log("")
write_log("=" * 60)
write_log("TRAINING DIMULAI")
write_log("=" * 60)
write_log("")

loss_history = []

model = MLPClassifier(
    hidden_layer_sizes=(16,8),
    activation="relu",
    warm_start=True,
    max_iter=1,
    random_state=42
)

total_epoch = 1000

for epoch in range(1, total_epoch + 1):
    
    model.fit(
        X_train,
        y_train
    )

    proba = model.predict_proba(X_train)

    loss = float(model.loss_)

    loss_history.append({
        "epoch": epoch,
        "loss": round(loss, 6),
        "turun": round(np.mean(proba[:,0]), 4),
        "stabil": round(np.mean(proba[:,1]), 4),
        "naik": round(np.mean(proba[:,2]), 4)
    })

    # update grafik realtime
    if epoch % 5 == 0:

        with open(
            LOSS_FILE,
            "w",
            encoding="utf8"
        ) as f:

            json.dump(
                loss_history,
                f
            )

    # update progress
    if epoch % 10 == 0:

        persen = 25 + int(
            (epoch / total_epoch) * 65
        )

        progress(
            persen,
            f"Training Epoch {epoch}/{total_epoch}"
        )

    # tulis log
    if epoch <= 20 or epoch % 25 == 0:

        write_log(
            f"Epoch {epoch:4d}"
            f" | Loss={loss:.6f}"
            f" | Turun={round(np.mean(proba[:,0]), 4):.4f}"
            f" | Stabil={round(np.mean(proba[:,1]), 4):.4f}"
            f" | Naik={round(np.mean(proba[:,2]), 4):.4f}"
        )

# ==========================================
# PREDIKSI
# ==========================================

progress(92, "Melakukan Prediksi")

write_log("")
write_log("=" * 60)
write_log("PREDIKSI")
write_log("=" * 60)

pred = model.predict(
    X_test
)

# ==========================================
# EVALUASI
# ==========================================

progress(95, "Menghitung Akurasi")

accuracy = accuracy_score(
    y_test,
    pred
)

precision = precision_score(
    y_test,
    pred,
    average="weighted",
    zero_division=0
)

recall = recall_score(
    y_test,
    pred,
    average="weighted",
    zero_division=0
)

f1 = f1_score(
    y_test,
    pred,
    average="weighted",
    zero_division=0
)

cm = confusion_matrix(
    y_test,
    pred
)

write_log("")
write_log("=" * 60)
write_log("HASIL EVALUASI")
write_log("=" * 60)

write_log(
    f"Accuracy  : {accuracy*100:.2f}%"
)

write_log(
    f"Precision : {precision*100:.2f}%"
)

write_log(
    f"Recall    : {recall*100:.2f}%"
)

write_log(
    f"F1 Score  : {f1*100:.2f}%"
)

write_log("")
write_log("Confusion Matrix")
write_log(str(cm))

# ==========================================
# SIMPAN HASIL
# ==========================================

progress(98, "Menyimpan Hasil")

hasil = {

    "accuracy":
        round(accuracy * 100, 2),

    "precision":
        round(precision * 100, 2),

    "recall":
        round(recall * 100, 2),

    "f1":
        round(f1 * 100, 2),

    "confusion_matrix":
        cm.tolist(),

    "bulan":
        df["Waktu Transaksi"]
        .astype(str)
        .tolist(),

    "pendapatan":
        df["pendapatan"]
        .tolist(),

    "loss_akhir":
        loss_history[-1]["loss"]
}

with open(
    RESULT_FILE,
    "w",
    encoding="utf8"
) as f:

    json.dump(
        hasil,
        f,
        ensure_ascii=False
    )

write_log("")
write_log("=" * 60)
write_log("TRAINING SELESAI")
write_log("=" * 60)

progress(
    100,
    "Training Selesai"
)