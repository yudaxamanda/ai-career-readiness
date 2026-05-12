from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib

app = Flask(__name__)
CORS(app) # Mengizinkan akses dari HTML lokal

# Load model
model = joblib.load('model_karir_simple.pkl')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        # Susun input
        input_features = [
            float(data['ai_usage']),
            float(data['dependency']),
            float(data['study_hours']),
            float(data['sleep']),
            float(data['stress'])
        ]
        
        # Prediksi
        prediction = model.predict([input_features])
        return jsonify({'score': round(prediction[0], 2)})
        
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    print("=========================================")
    print("SERVER API AKTIF! Jangan tutup terminal ini.")
    print("=========================================")
    app.run(debug=True, port=5000)