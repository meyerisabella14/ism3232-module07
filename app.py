# app.py
# Author: Isabella Meyer

import streamlit as st

from agent import SupportChatbot
from database import (
    all_classes,
    approve_request,
    class_ids,
    class_report,
    create_tables,
    reject_request,
    update_available_spots,
    waiting_requests,
)
from fallback_model import FallbackModel
from keyword_model import KeywordModel
from ollama_model import OllamaModel
from settings import DB_FILE, INSTRUCTIONS, MODEL_NAME
from tools import PilatesTools

COURSE_MODEL = "Course model, keyword rules if it is down"
KEYWORDS_ONLY = "Keyword rules only (no AI)"


def make_model(choice):
    """Return the model the sidebar asks for."""
    if choice == KEYWORDS_ONLY:
        return KeywordModel()
    return FallbackModel(OllamaModel(MODEL_NAME), KeywordModel())


def show(text):
    """Write text in the page. A $ is escaped so Streamlit does not read it as math."""
    st.markdown(text.replace("$", "\\$"))


create_tables(DB_FILE)
st.title("Pilates Tools")
choice = st.sidebar.radio("Model", [COURSE_MODEL, KEYWORDS_ONLY])
st.sidebar.caption(
    "If Ollama is not running, the keyword rules answer instead. "
    "They can look things up but cannot file a class change request."
)

if "bot" not in st.session_state:
    tools = PilatesTools(DB_FILE)
    st.session_state.bot = SupportChatbot("Bella", INSTRUCTIONS, tools, KeywordModel())
bot = st.session_state.bot
bot.model = make_model(choice)

chat_tab, staff_tab = st.tabs(["Chat", "Staff"])

with chat_tab:
    for message in bot.history:
        if message["role"] != "tool":
            with st.chat_message(message["role"]):
                show(message["content"])
    user_message = st.chat_input(
        "Ask Bella about a class, availability, or a class change request"
    )
    if user_message:
        with st.spinner("Bella is thinking..."):
            bot.respond(user_message)
        st.rerun()


with staff_tab:
    if "notice" in st.session_state:
        st.success(st.session_state.notice)
        del st.session_state.notice

    st.subheader("Waiting for approval")
    waiting = waiting_requests(DB_FILE)
    if waiting == []:
        st.write("Nothing is waiting.")
    for request in waiting:
        number = request["request_id"]
        text_col, approve_col, reject_col = st.columns([4, 1, 1])
        text_col.text(
            f"Request {number}: {request['class_id']} - {request['request_type']}"
        )

        if approve_col.button("Approve", key=f"approve{number}"):
            st.session_state.notice = approve_request(DB_FILE, number)
            st.rerun()
        if reject_col.button("Reject", key=f"reject{number}"):
            st.session_state.notice = reject_request(DB_FILE, number)
            st.rerun()

    st.subheader("Pilates Classes")
    st.dataframe(all_classes(DB_FILE))

    st.subheader("Classes by type")
    st.dataframe(class_report(DB_FILE))

    st.subheader("Update available spots")
    with st.form("update_available_spots"):
        name = st.selectbox("Class", class_ids(DB_FILE))
        stock = st.number_input("New available spots", min_value=0, step=1)
        if st.form_submit_button("Save"):
            update_available_spots(DB_FILE, name, int(stock))
            st.session_state.notice = f"The {name} now has {int(stock)}available spots."
            st.rerun()
