import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Result Analyzer", layout="wide")

st.title("🎓 Student Result Analyzer")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

def calculate_grade(percentage):
    if percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("📄 Raw Data")
    st.dataframe(df)

    # Assuming subjects start from column 2 onward
    subjects = df.columns[1:]

    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = df["Percentage"].apply(calculate_grade)

    st.subheader("📊 Analyzed Results")
    st.dataframe(df)

    st.subheader("📈 Performance Chart")
    st.bar_chart(df.set_index(df.columns[0])["Total"])

    topper = df.loc[df["Total"].idxmax()]
    st.success(f"🏆 Topper: {topper[0]} with {topper['Total']} marks")

    # Download button
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button("⬇️ Download Results", csv, "results.csv", "text/csv")

else:
    st.info("Please upload a CSV file to begin.")
