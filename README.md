# 📚 AI Exam Score Predictor

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-blue?logo=python">
  <img src="https://img.shields.io/badge/XGBoost-Machine_Learning-orange">
  <img src="https://img.shields.io/badge/Streamlit-Web_App-red?logo=streamlit">
  <img src="https://img.shields.io/badge/Scikit--Learn-ML-yellow?logo=scikitlearn">
  <img src="https://img.shields.io/badge/Pandas-Data_Analysis-blue?logo=pandas">
  <img src="https://img.shields.io/badge/NumPy-Numerical_Computing-blue?logo=numpy">
  <img src="https://img.shields.io/badge/License-MIT-green">
</p>

---

# 🎯 Project Overview

**AI Exam Score Predictor** is a Machine Learning web application that predicts a student's expected exam score based on multiple academic and personal factors.

The model is trained using the powerful **XGBoost Regressor**, enabling accurate score predictions from user-provided inputs. The application is deployed with **Streamlit**, allowing users to interact with the model through a clean and intuitive interface.

This project demonstrates the complete Machine Learning workflow—from data preprocessing and model training to deployment.

---

# ✨ Features

- 🎓 Predict student exam scores instantly
- ⚡ Fast predictions using XGBoost
- 📊 Interactive Streamlit interface
- 🧠 Machine Learning-powered predictions
- 🔄 Automatic preprocessing using Label Encoders
- 💻 Simple and user-friendly UI

---

# 🛠️ Tech Stack

| Category | Technologies |
|-----------|--------------|
| Programming Language | Python |
| Machine Learning | XGBoost |
| Data Processing | Pandas, NumPy |
| Model Persistence | Pickle |
| Web Framework | Streamlit |
| Libraries | Scikit-learn |

---

# 📂 Project Structure

```
exam-score-predictor/
│
├── app.py
├── requirements.txt
├── README.md
│
├── best_xgb_model.pkl
└── label_encoders.pkl
```

---

# ⚙️ Workflow

The application follows these steps:

1. User enters student information.
2. Input data is preprocessed.
3. Categorical values are transformed using Label Encoders.
4. The processed data is passed to the trained XGBoost model.
5. The model predicts the expected exam score.
6. The predicted score is displayed instantly.

---

# 🧠 Machine Learning Pipeline

### Data Preprocessing

- Missing value handling
- Feature Encoding
- Label Encoding
- Feature Selection

### Model Training

The prediction model is built using:

- XGBoost Regressor

The trained model is serialized using Pickle for deployment.

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/Shashwatsoni06/exam-score-predictor.git
```

## Navigate to Project Folder

```bash
cd exam-score-predictor
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

---

# 📦 Dependencies

The project uses:

- Streamlit
- Pandas
- NumPy
- Scikit-learn
- XGBoost

Install everything using:

```bash
pip install -r requirements.txt
```

---

# 📸 Application Preview

## 🏠 Home Screen

> *<img width="2880" height="1344" alt="image" src="https://github.com/user-attachments/assets/6160cea4-fbe9-44dd-987b-e63fa7a18c01" />
*

---

## 📈 Prediction Result

> *<img width="2880" height="1312" alt="image" src="https://github.com/user-attachments/assets/8fcbe534-c063-4a27-ae12-04e666a0ccd5" />
*

---

# 🎯 Future Improvements

- Student performance dashboard
- Model comparison (Random Forest, CatBoost, LightGBM)
- Feature importance visualization
- Probability confidence score
- REST API deployment
- Cloud deployment (Render/Hugging Face/AWS)
- Database integration
- User authentication

---

# 💡 What I Learned

This project helped me gain practical experience in:

- Machine Learning Regression
- XGBoost
- Feature Engineering
- Label Encoding
- Model Serialization
- Streamlit Deployment
- Data Preprocessing
- Building End-to-End ML Applications

---

# 🤝 Contributing

Contributions are always welcome.

If you'd like to improve this project:

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push the branch

```bash
git push origin feature-name
```

5. Open a Pull Request

---

# 👨‍💻 Author

## Shashwat Soni

- 💼 **LinkedIn:** https://www.linkedin.com/in/shashwat-soni/
- 💻 **GitHub:** https://github.com/Shashwatsoni06
- Live Demo:   https://exam-score-predictor-hkesyhtrcz4xaxulwm7hzs.streamlit.app/

---

# ⭐ Show Your Support

If you found this project useful,

⭐ Star this repository

🍴 Fork it

📢 Share it with others

---

<p align="center">

### Made with ❤️ using Python, XGBoost, Machine Learning & Streamlit

</p>
