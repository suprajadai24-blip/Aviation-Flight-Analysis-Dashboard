
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Aviation Analytics Dashboard",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. LOAD DATASET
# =====================================================

@st.cache_data
def load_data():
    data = pd.read_csv("dataset/aviation_cleaned.csv")
    data["Flight_Date"] = pd.to_datetime(data["Flight_Date"])
    return data

df = load_data()

# =====================================================
# 3. DASHBOARD TITLE
# =====================================================

st.title("✈️ Aviation & Travel Analytics Dashboard")

st.markdown(
    "### Flight Delays, Cancellation Patterns & Airline Reliability"
)

st.caption(
    "An interactive analysis of flight operations, "
    "airline performance and cancellation trends."
)

st.divider()

# =====================================================
# 4. SIDEBAR FILTERS
# =====================================================

st.sidebar.title("🔍 Dashboard Filters")

airline_options = sorted(df["Airline_Name"].unique())

selected_airlines = st.sidebar.multiselect(
    "Select Airlines",
    options=airline_options,
    default=airline_options
)

month_names = {
    1: "January", 2: "February", 3: "March",
    4: "April", 5: "May", 6: "June",
    7: "July", 8: "August", 9: "September",
    10: "October", 11: "November", 12: "December"
}

available_months = sorted(df["Month"].unique())

selected_months = st.sidebar.multiselect(
    "Select Months",
    options=available_months,
    default=available_months,
    format_func=lambda x: month_names[x]
)

# Apply filters
filtered_df = df[
    (df["Airline_Name"].isin(selected_airlines)) &
    (df["Month"].isin(selected_months))
].copy()

if filtered_df.empty:
    st.warning("No flights match the selected filters.")
    st.stop()

completed = filtered_df[filtered_df["Cancelled"] == 0].copy()
cancelled = filtered_df[filtered_df["Cancelled"] == 1].copy()

# =====================================================
# 5. KEY PERFORMANCE INDICATORS
# =====================================================

st.subheader("📊 Key Performance Indicators")

total_flights = len(filtered_df)
total_completed = len(completed)
total_cancelled = len(cancelled)

cancellation_rate = (
    total_cancelled / total_flights * 100
    if total_flights else 0
)

average_departure = (
    completed["Departure_Delay_Minutes"].mean()
    if not completed.empty else 0
)

average_arrival = (
    completed["Arrival_Delay_Minutes"].mean()
    if not completed.empty else 0
)

k1, k2, k3 = st.columns(3)

k1.metric("Total Flights", f"{total_flights:,}")
k2.metric("Completed Flights", f"{total_completed:,}")
k3.metric("Cancelled Flights", f"{total_cancelled:,}")

k4, k5, k6 = st.columns(3)

k4.metric("Cancellation Rate", f"{cancellation_rate:.2f}%")
k5.metric("Avg. Departure Delay", f"{average_departure:.2f} min")
k6.metric("Avg. Arrival Delay", f"{average_arrival:.2f} min")

st.divider()

# =====================================================
# 6. FLIGHT VOLUME ANALYSIS
# =====================================================

st.subheader("📅 Flight Volume Analysis")

monthly_volume = (
    filtered_df.groupby("Month")
    .size()
    .reset_index(name="Number of Flights")
)

monthly_volume["Month Name"] = monthly_volume["Month"].map(month_names)

fig_monthly = px.bar(
    monthly_volume,
    x="Month Name",
    y="Number of Flights",
    title="Monthly Flight Volume",
    text="Number of Flights",
    color="Number of Flights",
    color_continuous_scale="Blues"
)

fig_monthly.update_layout(
    xaxis_title="Month",
    yaxis_title="Number of Flights",
    showlegend=False
)

st.plotly_chart(fig_monthly, use_container_width=True)

# =====================================================
# 7. DEPARTURE AND ARRIVAL DELAY ANALYSIS
# =====================================================

st.subheader("⏱️ Flight Delay Analysis")

if not completed.empty:

    col1, col2 = st.columns(2)

    with col1:
        fig_departure = px.histogram(
            completed,
            x="Departure_Delay_Minutes",
            nbins=30,
            title="Distribution of Departure Delays",
            color_discrete_sequence=["#4472C4"]
        )

        fig_departure.add_vline(
            x=average_departure,
            line_dash="dash",
            annotation_text="Average Delay"
        )

        fig_departure.update_layout(
            xaxis_title="Departure Delay (Minutes)",
            yaxis_title="Number of Flights"
        )

        st.plotly_chart(fig_departure, use_container_width=True)

    with col2:
        delay_comparison = completed[
            ["Departure_Delay_Minutes", "Arrival_Delay_Minutes"]
        ].melt(
            var_name="Delay Type",
            value_name="Delay (Minutes)"
        )

        fig_box = px.box(
            delay_comparison,
            x="Delay Type",
            y="Delay (Minutes)",
            color="Delay Type",
            title="Departure vs Arrival Delays"
        )

        st.plotly_chart(fig_box, use_container_width=True)

# =====================================================
# 8. AIRLINE PERFORMANCE
# =====================================================

st.divider()
st.subheader("✈️ Airline Performance Analysis")

airline_performance = (
    filtered_df.groupby("Airline_Name")
    .agg(
        Total_Flights=("Flight_ID", "count"),
        Cancelled_Flights=("Cancelled", "sum")
    )
    .reset_index()
)

airline_performance["Cancellation_Rate"] = (
    airline_performance["Cancelled_Flights"] /
    airline_performance["Total_Flights"] * 100
)

airline_performance = airline_performance.sort_values(
    "Cancellation_Rate", ascending=False
)

col3, col4 = st.columns(2)

with col3:
    fig_cancel_rate = px.bar(
        airline_performance,
        x="Airline_Name",
        y="Cancellation_Rate",
        title="Cancellation Rate by Airline",
        color="Cancellation_Rate",
        color_continuous_scale="Reds"
    )

    fig_cancel_rate.update_layout(
        xaxis_title="Airline",
        yaxis_title="Cancellation Rate (%)",
        xaxis_tickangle=-35
    )

    st.plotly_chart(fig_cancel_rate, use_container_width=True)

with col4:
    airline_delays = (
        completed.groupby("Airline_Name")[
            "Departure_Delay_Minutes"
        ]
        .mean()
        .reset_index()
    )

    fig_airline_delay = px.bar(
        airline_delays,
        x="Airline_Name",
        y="Departure_Delay_Minutes",
        title="Average Departure Delay by Airline",
        color="Departure_Delay_Minutes",
        color_continuous_scale="Oranges"
    )

    fig_airline_delay.update_layout(
        xaxis_title="Airline",
        yaxis_title="Average Delay (Minutes)",
        xaxis_tickangle=-35
    )

    st.plotly_chart(fig_airline_delay, use_container_width=True)

st.markdown("#### Airline Cancellation Details")

st.dataframe(
    airline_performance.rename(columns={
        "Airline_Name": "Airline",
        "Total_Flights": "Total Flights",
        "Cancelled_Flights": "Cancelled Flights",
        "Cancellation_Rate": "Cancellation Rate (%)"
    }).round(2),
    use_container_width=True,
    hide_index=True
)

# =====================================================
# 9. CANCELLATION REASONS
# =====================================================

st.divider()
st.subheader("❌ Flight Cancellation Analysis")

if not cancelled.empty:

    cancellation_reasons = (
        cancelled["Cancellation_Reason"]
        .value_counts()
        .reset_index()
    )

    cancellation_reasons.columns = [
        "Cancellation Reason",
        "Number of Flights"
    ]

    col5, col6 = st.columns(2)

    with col5:
        fig_reasons = px.pie(
            cancellation_reasons,
            names="Cancellation Reason",
            values="Number of Flights",
            title="Cancellation Reasons Distribution",
            hole=0.4
        )

        st.plotly_chart(fig_reasons, use_container_width=True)

    with col6:
        fig_reason_bar = px.bar(
            cancellation_reasons,
            x="Cancellation Reason",
            y="Number of Flights",
            title="Cancellations by Reason",
            color="Number of Flights",
            color_continuous_scale="Reds"
        )

        st.plotly_chart(fig_reason_bar, use_container_width=True)

else:
    st.info("No cancelled flights in the selected filters.")

# =====================================================
# 10. DELAY CAUSE ANALYSIS
# =====================================================

st.divider()
st.subheader("🌦️ Major Causes of Flight Delays")

delay_columns = {
    "Weather": "Weather_Delay_Minutes",
    "Air System": "Air_System_Delay_Minutes",
    "Airline": "Airline_Delay_Minutes",
    "Late Aircraft": "Late_Aircraft_Delay_Minutes",
    "Security": "Security_Delay_Minutes"
}

delay_data = pd.DataFrame({
    "Delay Cause": list(delay_columns.keys()),
    "Total Delay Minutes": [
        completed[col].sum()
        for col in delay_columns.values()
    ]
})

fig_causes = px.bar(
    delay_data,
    x="Delay Cause",
    y="Total Delay Minutes",
    title="Total Delay Minutes by Cause",
    color="Total Delay Minutes",
    color_continuous_scale="Oranges",
    text="Total Delay Minutes"
)

st.plotly_chart(fig_causes, use_container_width=True)

# =====================================================
# 11. MONTHLY DELAY TREND
# =====================================================

st.divider()
st.subheader("📈 Monthly Departure Delay Trend")

if not completed.empty:

    monthly_delay = (
        completed.groupby("Month")["Departure_Delay_Minutes"]
        .mean()
        .reset_index()
    )

    monthly_delay["Month Name"] = monthly_delay["Month"].map(month_names)

    fig_trend = px.line(
        monthly_delay,
        x="Month Name",
        y="Departure_Delay_Minutes",
        markers=True,
        title="Average Monthly Departure Delay",
        text="Departure_Delay_Minutes"
    )

    fig_trend.update_traces(
        texttemplate="%{text:.2f}",
        textposition="top center"
    )

    st.plotly_chart(fig_trend, use_container_width=True)

# =====================================================
# 12. CORRELATION HEATMAP
# =====================================================

st.divider()
st.subheader("🔗 Correlation Analysis")

numerical_columns = [
    "Departure_Delay_Minutes",
    "Arrival_Delay_Minutes",
    "Weather_Delay_Minutes",
    "Air_System_Delay_Minutes",
    "Airline_Delay_Minutes",
    "Late_Aircraft_Delay_Minutes",
    "Security_Delay_Minutes"
]

correlation = completed[numerical_columns].corr()

fig_heatmap = px.imshow(
    correlation,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    zmin=-1,
    zmax=1,
    title="Correlation Heatmap of Flight Variables",
    aspect="auto"
)

st.plotly_chart(fig_heatmap, use_container_width=True)

# =====================================================
# 13. DETAILED FLIGHT DATA
# =====================================================

st.divider()
st.subheader("📋 Detailed Flight Records")

with st.expander("View Flight Dataset"):

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Filtered Dataset",
        data=csv_data,
        file_name="aviation_filtered_data.csv",
        mime="text/csv"
    )

# =====================================================
# 14. FOOTER
# =====================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center">
        <h4>✈️ Aviation & Travel Analytics</h4>
        <p>Data Analytics and Visualization - AAT Project</p>
        <p>Dataset: Synthetic educational dataset (1,000 records)</p>
        <p>Developed using Python, Pandas, Plotly and Streamlit</p>
    </div>
    """,
    unsafe_allow_html=True
)
