import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from model import train_kmeans, calculate_wcss

st.set_page_config(page_title="Customer Segmentation", layout="wide")

# Title
st.title("🛍️ Customer Segmentation using K-Means")
st.write("Upload your dataset and explore customer groups interactively.")

# File upload
file = st.file_uploader("📂 Upload Mall Customers CSV", type=["csv"])

if file is not None:
    # Load data
    data = pd.read_csv(file)
    st.markdown("---")
    st.subheader("📊 Dataset Preview")
    st.dataframe(data.head())
    st.markdown("---")
    st.subheader("📌 Dataset Info")
    st.write(data.describe())
    
    st.markdown("---")

    #add kpis
    st.subheader("📉 KPIs")
    col1, col2, col3 = st.columns(3)

    col1.metric("Total Customers", len(data))
    col2.metric("Avg Income", round(data['Annual Income (k$)'].mean(),2))
    col3.metric("Avg Spending", round(data['Spending Score (1-100)'].mean(),2))
    

    #add filters
    st.sidebar.header("🔍 Filters")

    # Gender filter
    if 'Gender' in data.columns:
        gender = st.sidebar.selectbox("Select Gender", ["All"] + list(data['Gender'].unique()))

        if gender != "All":
            data = data[data['Gender'] == gender]


    st.markdown("---")
    # Feature selection
    st.subheader("🎯 Select Features for Clustering")
    columns = data.columns.tolist()
    selected_columns = st.multiselect(
        "Choose any 2 columns",
        columns,
        default=['Annual Income (k$)', 'Spending Score (1-100)']
    )

    if len(selected_columns) == 2:
        x = data[selected_columns]

        st.markdown("---")
        # Elbow Method
        st.subheader("📉 Elbow Method")
        wcss = calculate_wcss(x)
        col1, col2, col3 = st.columns([1,2,1])
        with col2:
            fig1, ax1 = plt.subplots(figsize=(4, 3))
            ax1.plot(range(1, len(wcss)+1), wcss, marker='o')
            ax1.set_title("Elbow Method")
            ax1.set_xlabel("Number of Clusters")
            ax1.set_ylabel("WCSS")
            plt.tight_layout()
            st.pyplot(fig1, use_container_width=False)

        st.markdown("---")
        # Cluster selection
        st.subheader("⚙️ Choose Number of Clusters")
        k = st.slider("Select K", 2, 10, 5)

        st.markdown("---")
        # Train model
        model, labels = train_kmeans(x, k)
        data['Cluster'] = labels

        st.subheader("📊 Clustered Data")
        st.dataframe(data)

        st.markdown("---")
        # Visualization
        st.subheader("📍 Cluster Visualization")
        col1, col2, col3 = st.columns([1,2,1])
        with col2:
            fig2, ax2 = plt.subplots(figsize=(6,5))

            for i in range(k):
                ax2.scatter(
                    x.iloc[labels == i, 0],
                    x.iloc[labels == i, 1],
                    label=f'Cluster {i}'
                )

        # Centroids
            ax2.scatter(
                model.cluster_centers_[:, 0],
                model.cluster_centers_[:, 1],
                s=50,
                c='black',
                label='Centroids'
            )

            ax2.set_xlabel(selected_columns[0])
            ax2.set_ylabel(selected_columns[1])
            ax2.legend()
            ax2.grid()
            plt.tight_layout()

            st.pyplot(fig2, use_container_width=False)

        st.markdown("---")
        

        # Insights
        st.subheader("🧠 Cluster Insights")
        if 'Cluster' in data.columns:
            clean_data = data.drop(columns=['CustomerID', 'Age'], errors='ignore')
            cluster_summary = clean_data.groupby('Cluster')[[
                'Annual Income (k$)', 
                'Spending Score (1-100)'
            ]].mean().round(2)

            # Display
            st.dataframe(cluster_summary, use_container_width=True)

        else:
            st.warning("⚠️ Please run clustering first to see insights.")

        st.markdown("---")
        st.write("### 📌 Interpretation Tips:")
        st.write("""
        - High Income + High Spending → 💎 Target Customers
        - High Income + Low Spending → 🎯 Potential Customers
        - Low Income + High Spending → 🛍️ Impulsive Buyers
        - Low Income + Low Spending → 💰 Budget Customers
        """)

        st.markdown("---")
        st.subheader("🧠 Business Insights")

        for i in range(k):
            cluster_data = data[data['Cluster'] == i]

            income = cluster_data['Annual Income (k$)'].mean()
            spending = cluster_data['Spending Score (1-100)'].mean()

            if income > 60 and spending > 60:
                st.write(f"Cluster {i}: 💎 High Value Customers")
            elif income > 60 and spending < 40:
                st.write(f"Cluster {i}: 🎯 Potential Customers")
            else:
                st.write(f"Cluster {i}: 💰 Budget Customers")

        st.markdown("---")
        # Download option
        st.subheader("⬇️ Download Results")
        csv = data.to_csv(index=False).encode('utf-8')
        st.download_button(
            "Download Clustered Data",
            csv,
            "clustered_customers.csv",
            "text/csv"
        )

    else:
        st.warning("⚠️ Please select exactly 2 columns for clustering")

else:
    st.info("👆 Upload a CSV file to begin")