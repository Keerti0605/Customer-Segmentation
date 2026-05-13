# 🛍️ Customer Segmentation using K-Means Clustering

## 📌 Project Overview
This project focuses on segmenting customers based on their purchasing behavior using **K-Means Clustering**.  
The goal is to identify different groups of customers so businesses can take better marketing decisions.

An interactive web application is built using **Streamlit**, allowing users to upload data, visualize clusters, and gain insights.

---

## 🎯 Problem Statement
Businesses have a large number of customers with different behaviors.  
It is difficult to target all customers in the same way.

👉 This project helps to:
- Group customers into segments
- Identify high-value customers
- Improve marketing strategies

---

## 📊 Dataset
The dataset contains the following features:

- Customer ID
- Gender
- Age
- Annual Income (k$)
- Spending Score (1–100)

---

## ⚙️ Technologies Used

- Python 🐍
- Pandas
- NumPy
- Matplotlib & Seaborn
- Scikit-learn
- Streamlit 🌐

---

## 🧠 Machine Learning Approach

### 1. Data Preprocessing
- Selected relevant features:
  - Annual Income
  - Spending Score

### 2. Finding Optimal Clusters
- Used **Elbow Method** to determine best value of K

### 3. Model Used
- K-Means Clustering Algorithm

### 4. Cluster Visualization
- Customers grouped into clusters using scatter plots

---

## 🌐 Web Application Features

- 📂 Upload CSV file
- 🎯 Select features for clustering
- 📉 Elbow method visualization
- ⚙️ Choose number of clusters (K)
- 📊 Interactive cluster visualization
- 🧠 Business insights for each cluster
- ⬇️ Download clustered dataset

---

## 📈 Business Insights

Based on clustering:

- 💎 High Income + High Spending → Target Customers  
- 🎯 High Income + Low Spending → Potential Customers  
- 🛍️ Low Income + High Spending → Impulsive Buyers  
- 💰 Low Income + Low Spending → Budget Customers  

---

## ▶️ How to Run the Project

### 1. Install Dependencies
```bash
pip install -r requirements.txt