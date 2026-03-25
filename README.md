🌾 Agri AI

Agri AI is an AI-powered agriculture analytics system designed to assist in crop prediction and smart farming decisions using machine learning techniques. The project focuses on building predictive models, processing agricultural datasets, and exposing functionality through modular scripts and APIs.

🚀 Features
🌱 Crop prediction using machine learning models
📊 Data preprocessing and dataset handling
🧠 Model training and evaluation pipeline
🔌 API integration for serving predictions
⚙️ Modular code structure for scalability

🛠️ Tech Stack
Language: Python
Libraries: Pandas, NumPy, Scikit-learn
Backend: FastAPI (API server)
ML Pipeline: Custom training scripts
Tools: Logging, dataset utilities

📂 Project Structure
agri_ai/
│── phase1/
│ ├── api/ # API server (FastAPI)
│ │ └── server.py
│ ├── model/ # ML model logic
│ │ └── model.py
│ ├── utils/ # Dataset & helper functions
│ │ └── dataset.py
│ ├── train.py # Model training script
│ ├── demo.py # Demo/testing script
│
│── requirements.txt # Dependencies
│── README.md # Project documentation

⚙️ Installation
git clone https://github.com/yourusername/agri_ai.git
cd agri_ai
pip install -r requirements.txt

▶️ Usage
🔹 Train Model
python phase1/train.py
🔹 Run API Server
python phase1/api/server.py
🔹 Run Demo
python phase1/demo.py

📊 How It Works
Dataset is loaded and preprocessed using utility functions
Machine learning model is trained using train.py
Model is saved and used for predictions
API exposes endpoints to interact with the model
Demo script allows testing predictions locally

📌 Future Improvements
🌦️ Weather data integration
📱 Mobile app integration
📈 Advanced ML/DL models
🧠 Real-time prediction system
🌍 Deployment on cloud

👨‍💻 Author
Mrugesh Kansara (meet)
