import streamlit as st
from workflow import app
from conversation import Conversations
st.title("Support assistant")
if "conversation" not in st.session_state: st.session_state.conversation=Conversations()
if "history" not in st.session_state: st.session_state.history=[]
if st.button("Clear conversation"):
    st.session_state.conversation.clear("local")
    st.session_state.history=[]
for q,a in st.session_state.history:
    st.chat_message("user").write(q)
    st.chat_message("assistant").write(a)
if q:=st.chat_input("Ask for support"):
    result=st.session_state.conversation.respond("local",q,app)
    st.session_state.history=result["history"]
    st.rerun()
st.caption("Rule-based support and simulated tickets; no external ticket service.")
