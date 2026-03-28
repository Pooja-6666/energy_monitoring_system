import streamlit as st
import pandas as pd
import time
import os
import plotly.express as px

st.title("Real-Time Energy Monitoring Dashboard")

device_colors = {
    "AC": "red",
    "TV": "blue",
    "Fridge": "green",
    "Heater": "orange"
}

chart_placeholder = st.empty()

while True:

    if os.path.exists("energy_output"):

        files = os.listdir("energy_output")
        dataframes = []

        for file in files:

            if file.endswith(".csv"):

                path = f"energy_output/{file}"

                # skip empty files
                if os.path.getsize(path) == 0:
                    continue

                try:
                    df = pd.read_csv(path, header=None)
                    df.columns = ["device", "energy_usage"]
                    dataframes.append(df)
                except:
                    continue

        if dataframes:

            df = pd.concat(dataframes)

            device_usage = df.groupby("device")["energy_usage"].sum().reset_index()

            fig = px.bar(
                device_usage,
                x="device",
                y="energy_usage",
                color="device",
                color_discrete_map=device_colors,
                title="Energy Usage by Device"
            )

            chart_placeholder.empty()

            chart_placeholder.plotly_chart(
                fig,
                use_container_width=True,
                key=str(time.time())
            )

    time.sleep(5)