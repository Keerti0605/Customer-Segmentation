# 🛍️ Customer Segmentation Web App

## 📌 Description
Customer Segmentation Web App using K-Means Clustering and Streamlit.  
This project analyzes customer behavior based on **Annual Income** and **Spending Score** to generate meaningful business insights.

---

## 🎯 Objective
To group customers into different segments so businesses can:
- Identify target customers
- Improve marketing strategies
- Understand customer behavior

---

## 📊 Dataset
The dataset includes:
- CustomerID
- Gender
- Age
- Annual Income (k$)
- Spending Score (1–100)

---

## ⚙️ Tech Stack
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit

---

## 🧠 Machine Learning Approach

1. **Data Selection**
   - Used:
     - Annual Income
     - Spending Score

2. **Elbow Method**
   - Used to find optimal number of clusters (K)

3. **Model**
   - K-Means Clustering

4. **Visualization**
   - Scatter plots to show clusters

---

## 🌐 Features of the App

- 📂 Upload dataset (CSV)
- 📉 Elbow method graph
- 🎯 Select number of clusters (K)
- 📊 Cluster visualization
- 🧠 Cluster insights (mean values)
- ⬇️ Download clustered dataset

---

## 📈 Business Insights

- 💎 High Income + High Spending → Premium Customers  
- 🎯 High Income + Low Spending → Potential Customers  
- 🛍️ Low Income + High Spending → Impulsive Buyers  
- 💰 Low Income + Low Spending → Budget Customers  

---

## ▶️ How to Run Locally

1. Install dependencies:
```bash
pip install -r requirements.txt
