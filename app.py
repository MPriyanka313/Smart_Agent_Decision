import streamlit as st
from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

st.title("📊 Smart CPG Decision Support Agent")

st.write("Connected to Spark ✔")

# Test Spark table
try:
    df = spark.table("cpg.silver_sales")
    st.success(f"Rows in silver_sales: {df.count()}")
except Exception as e:
    st.error(f"Error connecting to table: {e}")
