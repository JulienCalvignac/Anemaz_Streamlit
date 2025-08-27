import pandas as pd
import streamlit as st
import paho.mqtt.client as mqtt
import plotly.express as px

data_source = "local_dummy" # "station_broker"

if data_source ==  "station_broker" : 
    ### ==== getting weather station measurements from MQTT broker =====
    # Define the MQTT broker details
    broker_address = "your.mqtt.broker.com"  # or IP address
    port = 1883  # Default MQTT port
    topic = "home/temperature"  # Topic you're subscribing to

    # Define the callback function for when a message is received
    def on_message(client, userdata, msg):
        print(f"Message received: {msg.payload.decode()}")

    # Create an MQTT client instance
    client = mqtt.Client()

    # Set up the message callback function
    client.on_message = on_message

    # Connect to the MQTT broker
    client.connect(broker_address, port, 60)

    # Subscribe to the topic
    client.subscribe(topic)

    # Start the MQTT loop to listen for incoming messages
    client.loop_forever()
else:
    data = pd.read_csv("local_dummy_data.csv")
    print(data.info())
    print(data.head())
    
# 1/get data from 
# 2/store data locally (sql_lite ?) or to supabase ?
# 3/ display data on a graph


# Author: Julien CALVIGNAC
st.set_page_config(layout="wide")
st.title('Anemaz')
st.write("Page web où seront affichés les relevés de la station météo de Mazerolles")

fig = px.line(data, x="DATE", y=["FF"], markers=True)
# fig.add_hline(y=df_filtered["wind_speed_max_nds"].mean(), line_dash="dash", line_color="red", annotation_text="Moyenne", annotation_position="top left")
# fig.add_hline(y=df_filtered["wind_speed_avg_nds"].mean(), line_dash="dash", line_color="blue", annotation_text="Moyenne", annotation_position="top left")
# fig.add_hline(y=df_filtered["wind_speed_min_nds"].mean(), line_dash="dash", line_color="blue", annotation_text="Moyenne", annotation_position="top left")
fig.update_layout(
    xaxis_title="Temps",  # Set the label for the x-axis
    yaxis_title="Vitesse Vent [nds]",  # Set the label for the y-axis
)
st.plotly_chart(fig, use_container_width=True)