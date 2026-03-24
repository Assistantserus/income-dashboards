import streamlit as st
import pandas as pd
import plotly.express as px

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="Income Dashboard", layout="wide")

st.title("📊 Income Analysis Dashboard")
st.caption("🔹 Interactive Dashboard using Python + Plotly")

# ------------------ LOAD DATA ------------------
df = pd.read_csv("adult.csv", header=None)

df.columns = [
    "age", "workclass", "fnlwgt", "education", "education_num",
    "marital_status", "occupation", "relationship", "race", "sex",
    "capital_gain", "capital_loss", "hours_per_week", "native_country", "income"
]

# ------------------ CLEAN DATA ------------------
df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)
df.replace('?', 'Unknown', inplace=True)

# ------------------ SIDEBAR ------------------
st.sidebar.header("🔍 Filters")

gender = st.sidebar.multiselect("Gender", df['sex'].unique(), default=df['sex'].unique())
income = st.sidebar.multiselect("Income", df['income'].unique(), default=df['income'].unique())
education = st.sidebar.multiselect("Education", df['education'].unique(), default=df['education'].unique())

# ------------------ FILTER ------------------
filtered_df = df[
    (df['sex'].isin(gender)) &
    (df['income'].isin(income)) &
    (df['education'].isin(education))
]

# ------------------ EMPTY CHECK ------------------
if filtered_df.empty:
    st.warning("⚠ No data available")
    st.stop()

# ------------------ KPI ------------------
st.subheader("📌 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Records", len(filtered_df))
col2.metric(">50K", (filtered_df['income'] == '>50K').sum())
col3.metric("<=50K", (filtered_df['income'] == '<=50K').sum())
col4.metric("Avg Age", round(filtered_df['age'].mean(),1))

st.markdown("---")

# ------------------ INCOME DISTRIBUTION FIX ------------------
income_df = filtered_df['income'].value_counts().reset_index()
income_df.columns = ['income', 'count']

# ------------------ ROW 1 ------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("📊 Income Distribution")
    fig1 = px.bar(income_df, x='income', y='count')
    fig1.update_layout(template="plotly_dark")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("📊 Education Distribution")
    fig2 = px.pie(filtered_df, names='education')
    fig2.update_layout(template="plotly_dark")
    st.plotly_chart(fig2, use_container_width=True)

with col3:
    st.subheader("📊 Age Distribution")
    fig3 = px.histogram(filtered_df, x='age')
    fig3.update_layout(template="plotly_dark")
    st.plotly_chart(fig3, use_container_width=True)

st.markdown("---")

# ------------------ ROW 2 ------------------
col4, col5, col6 = st.columns(3)

with col4:
    st.subheader("📊 Gender vs Income")
    cross = pd.crosstab(filtered_df['sex'], filtered_df['income']).reset_index()
    fig4 = px.bar(cross, x='sex', y=['<=50K','>50K'], barmode='group')
    fig4.update_layout(template="plotly_dark")
    st.plotly_chart(fig4, use_container_width=True)

with col5:
    st.subheader("📊 Workclass Distribution")
    fig5 = px.pie(filtered_df, names='workclass')
    fig5.update_layout(template="plotly_dark")
    st.plotly_chart(fig5, use_container_width=True)

with col6:
    st.subheader("📊 Hours per Week")
    fig6 = px.histogram(filtered_df, x='hours_per_week')
    fig6.update_layout(template="plotly_dark")
    st.plotly_chart(fig6, use_container_width=True)

st.markdown("---")

# ------------------ DATA ------------------
st.subheader("📄 Data Preview")
st.dataframe(filtered_df.head(10))

st.markdown("---")

st.success("✔ Dashboard updated dynamically based on filters")

st.markdown("✨ Made by Sneha | Data Analytics Project")