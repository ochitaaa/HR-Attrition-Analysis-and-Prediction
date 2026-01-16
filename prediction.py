import pandas as pd
import joblib

# Load model dan artefak
model = joblib.load("model.pkl")
feature_names = joblib.load("feature_names.pkl")
label_encoders = joblib.load("label_encoders.pkl")

# Load data baru
df = pd.read_csv("cleaned_employee_data.csv")

# Encode kolom kategorikal (handle unseen labels)
for col, le in label_encoders.items():
    # Ganti nilai tak dikenal dengan modus/kelas pertama
    df[col] = df[col].astype(str).apply(lambda x: x if x in le.classes_ else le.classes_[0])
    df[col] = le.transform(df[col])

# Ambil fitur sesuai urutan training
X = df[feature_names]

# Prediksi dengan threshold (0.38 dipilih berdasarkan F1-score optimal)
THRESHOLD = 0.38
proba = model.predict_proba(X)[:, 1]
prediction = (proba >= THRESHOLD).astype(int)

# Buat hasil akhir
result = pd.DataFrame({
    "EmployeeId": df["EmployeeId"],
    "Attrition_Prediction": ["Yes" if p == 1 else "No" for p in prediction],
    "Attrition_Probability": proba
})

# Tampilkan ringkasan
print(result["Attrition_Prediction"].value_counts())
result.to_csv("attrition_predictions.csv", index=False)