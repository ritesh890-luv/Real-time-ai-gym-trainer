import streamlit as st
from services.persistence.exercise_repositoy import get_or_create_user


def render_wall_login():
    if st.session_state.get("user_id") is not None:
        return True

    st.title("🏋️ Real Time AI Gym Trainer")
    st.markdown("### Welcome! Please enter a username to start.")

    with st.form("login_form", clear_on_submit=False):
        username = st.text_input(
            "Name (unique)",
            placeholder="unique name e.g. princekhunt"
        ).strip()

        submit_button = st.form_submit_button(
            "Start Session",
            width="stretch"
        )

    if submit_button:
        if not username:
            st.error("Name cannot be empty.")
            return False

        user = get_or_create_user(username)

        st.session_state["username"] = user["username"]
        st.session_state["user_id"] = user["id"]

        st.rerun()

    return False
