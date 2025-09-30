import requests
import streamlit as st
from streamlit_autorefresh import st_autorefresh

if "data" not in st.session_state:
    st.session_state["data"] = []

st_autorefresh(interval=10_000)


def get_iss_location():
    response = requests.get("https://api.wheretheiss.at/v1/satellites/25544")
    return response.json()


def main():
    st.title("Rastreo de la ISS")
    st.text("Este mapa muestra la posición actual de la ISS.")

    iss_data = get_iss_location()

    latitude = iss_data["latitude"]
    longitude = iss_data["longitude"]
    velocity = iss_data["velocity"]

    col1, col2, col3 = st.columns(3)
    col1.metric("Latitud", f"{latitude:.2f} °")
    col2.metric("Longitud", f"{longitude:.2f} °")
    col3.metric("Velocidad", f"{velocity:.2f} km/h")

    st.session_state["data"].append({"lat": latitude, "lon": longitude})

    st.map(st.session_state["data"], zoom=3)


if __name__ == "__main__":
    main()
