import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
import joblib

print("Membaca data...")
# Karena Anda sudah Open Folder di VS Code, kita cukup panggil nama filenya saja!
df = pd.read_csv('ai_dependency_career_anxiety_students.csv')

# Pilih 5 Fitur Utama
features = [
    'daily_ai_tool_usage_hrs', 
    'ai_dependency_score', 
    'daily_study_hours', 
    'sleep_hours', 
    'stress_level'
]
target = 'overall_career_readiness_score'

X = df[features]
y = df[target]

print("Menangani data kosong...")
imputer = SimpleImputer(strategy='median')
X_imputed = imputer.fit_transform(X)

print("Melatih model...")
X_train, X_test, y_train, y_test = train_test_split(X_imputed, y, test_size=0.2, random_state=42)
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

print("Menyimpan model...")
joblib.dump(model, 'model_karir_simple.pkl')
print("SELESAI! File 'model_karir_simple.pkl' berhasil dibuat di folder Anda.")
