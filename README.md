# 🍄 Mushroom Classification

A Machine Learning project that predicts whether a mushroom is **Edible** or **Poisonous** based on its physical characteristics.

The project uses **Scikit-learn** for model training and **Streamlit** to create an interactive web application.

## 🚀 Demo

Try the live Streamlit app:

👉 **[Mushroom Classification App](YOUR_STREAMLIT_APP_URL)**

## 📊 Dataset

This project uses the **Mushroom Dataset** from the UCI Machine Learning Repository.

You can download the dataset here:

👉 **[Download Mushroom Dataset](https://archive.ics.uci.edu/dataset/73/mushroom)**

After downloading the dataset, place `agaricus-lepiota.data` in the project directory.

## 🛠️ Technologies

* Python
* Pandas
* Scikit-learn
* Joblib
* Streamlit

## 📁 Project Structure

```text
Mushroom-Classification/
│
├── train.py
├── app.py
├── mushroom_model.pkl
├── agaricus-lepiota.data
├── requirements.txt
└── README.md
```

## ⚙️ Installation

Clone the repository:

```bash
git clone "git@github.com:fafano/mushroom-classification.git"
cd Mushroom-Classification
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## 🧠 Train the Model

First, download the dataset and place `agaricus-lepiota.data` in the project directory.

Then run:

```bash
python train.py
```

The script trains multiple Machine Learning models, compares their performance, selects the best model, and saves it as:

```text
mushroom_model.pkl
```

## 🌐 Run the Web App

After training the model, run:

```bash
streamlit run app.py
```

The Streamlit application allows users to enter mushroom characteristics and predicts whether the mushroom is **Edible** or **Poisonous**.

## 📌 Note

This project is created for educational and Machine Learning practice purposes. The prediction should **not** be used to determine whether a real mushroom is safe to eat.

## 📄 License

This project is licensed under the MIT License.
