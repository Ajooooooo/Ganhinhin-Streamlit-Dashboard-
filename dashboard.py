import duckdb
import streamlit as st

st.title("Sample Dashboard")

total, purchases, avg_duration = duckdb.sql("""
    SELECT
        COUNT(*),
        SUM(CASE WHEN session_purchase_made THEN 1 ELSE 0 END),
        ROUND(AVG(session_duration_minutes), 1)
    FROM 'cleaned.parquet'
""").fetchall()[0]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sessions", total)
col2.metric("Purchases", purchases)
col3.metric("Conversion Rate", f"{purchases / total * 100:.1f}%")
col4.metric("Avg Duration (min)", avg_duration)

st.subheader("Sessions by Device")
rows = duckdb.sql("""
    SELECT device_type, COUNT(*)
    FROM 'cleaned.parquet'
    GROUP BY device_type
""").fetchall()
st.bar_chart(dict(rows))

st.subheader("Sessions by Browser")
rows = duckdb.sql("""
    SELECT browser, COUNT(*)
    FROM 'cleaned.parquet'
    GROUP BY browser
""").fetchall()
st.bar_chart(dict(rows))

st.subheader("Sessions per Month")
rows = duckdb.sql("""
    SELECT STRFTIME(session_date, '%Y-%m'), COUNT(*)
    FROM 'cleaned.parquet'
    GROUP BY 1
    ORDER BY 1
""").fetchall()
st.bar_chart(dict(rows))