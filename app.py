import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ======================
# Overview Function
# ======================
def overview(df: pd.DataFrame):
    st.subheader("📌 Basic Information")
    st.write(df.info())   # Will not render well in Streamlit, better to use describe + shape below
    
    st.write("### 🔹 Statistical Overview (Numeric)")
    st.dataframe(df.describe())

    st.write("### 🔹 Size and Shape")
    st.write(f"Total Rows : {len(df)} | Total Columns : {df.shape[1]}")

    st.write("### 🔹 Missing Values")
    st.dataframe(df.isnull().sum())

    st.write("### 🔹 Duplicates")
    st.write(f"Total Duplicate Rows: {df.duplicated().sum()}")

    st.write("### 🔹 Categorical Features Summary")
    for col in df.select_dtypes(include=["object", "category"]).columns:
        st.write(f"**Column: {col}**")
        st.dataframe(df[col].value_counts().head(10))

# ======================
# Visualization Class
# ======================
class Visualize:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def boxplots(self, cols=None):
        if cols is None:
            cols = self.df.select_dtypes(include="number").columns
        for col in cols:
            fig, ax = plt.subplots()
            sns.boxplot(x=self.df[col], ax=ax)
            ax.set_title(f"Boxplot of {col}")
            st.pyplot(fig)

    def histograms(self, cols=None):
        if cols is None:
            cols = self.df.select_dtypes(include="number").columns
        for col in cols:
            fig, ax = plt.subplots()
            sns.histplot(self.df[col], kde=True, ax=ax)
            ax.set_title(f"Histogram of {col}")
            st.pyplot(fig)

    def correlation_plot(self):
        corr = self.df.select_dtypes(include="number").corr()
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.heatmap(corr, annot=True, fmt=".1f", cmap="coolwarm", ax=ax)
        ax.set_title("Correlation Heatmap")
        st.pyplot(fig)

# ======================
# Streamlit App
# ======================
def main():
    st.title("📊 Student Scores EDA App")

    # File Upload
    file = st.file_uploader("Upload your CSV file", type=["csv"])
    if file is not None:
        df = pd.read_csv(file)

        st.success("✅ File uploaded successfully!")

        # Show raw data
        if st.checkbox("Show Raw Data"):
            st.dataframe(df.head())

        # Overview
        if st.checkbox("Show Data Overview"):
            overview(df)

        # Visualization
        viz = Visualize(df)

        st.subheader("📈 Visualizations")
        option = st.selectbox("Choose a visualization", 
                              ["Histogram", "Boxplot", "Correlation Heatmap"])
        
        if option == "Histogram":
            viz.histograms()
        elif option == "Boxplot":
            viz.boxplots()
        elif option == "Correlation Heatmap":
            viz.correlation_plot()

if __name__ == "__main__":
    main()
