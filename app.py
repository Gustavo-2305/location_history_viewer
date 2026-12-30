import streamlit as st
from streamlit_folium import st_folium

from backend import Backend
from backend import _get_unix

if "backend" not in st.session_state:
    st.session_state.backend = Backend()

bc = st.session_state.backend

st.title("Location History Rewind")

st.set_page_config(layout="wide")
col1, col2 = st.columns([1, 4])

months = [
    "Jan/2026", "Fev", "Mar", "Abr",
    "Mai", "Jun", "Jul", "Ago",
    "Set", "Out", "Nov", "Dez",
    "Jan/2027"
]

def next_month():
    first_index = months.index(st.session_state.first_month)
    last_index = months.index(st.session_state.last_month)

    if last_index < len(months) - 1:
        st.session_state.first_month = months[first_index + 1]
        st.session_state.last_month = months[last_index + 1]

def previous_month():
    first_index = months.index(st.session_state.first_month)
    last_index = months.index(st.session_state.last_month)

    if first_index > 0:
        st.session_state.first_month = months[first_index - 1]
        st.session_state.last_month = months[last_index - 1]

with col1:
    st.header("Filters")

    # Valores iniciais
    if "first_month" not in st.session_state:
        st.session_state.first_month = "Jan/2026"

    if "last_month" not in st.session_state:
        st.session_state.last_month = "Jan/2027"

    first_month = st.select_slider(
        "First Month",
        options=months,
        key="first_month"
    )

    last_month = st.select_slider(
        "Last Month",
        options=months,
        key="last_month"
    )

    st.write("")

    btn1, btn2 = st.columns(2)

    with btn1:
        st.button(
            "Previous Month",
            on_click=previous_month,
            use_container_width=True
        )

    with btn2:
        st.button(
            "Next Month",
            on_click=next_month,
            use_container_width=True
        )

with col2:
    map = bc.get_map(_get_unix(first_month), _get_unix(last_month))
    map_data = st_folium(map, width=None, height=700)

    if map_data:
        bc.update_pos(map_data["center"], map_data["zoom"])