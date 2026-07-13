import streamlit as st
import json
import os
from openai import OpenAI
# Create OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Streamlit config
st.set_page_config(page_title="Helixa", layout="centered")

st.title("🧬 Helixa")
st.caption("A Living Health Chronicle")

# Load patient data
with open("data/patient_timeline.json", "r") as f:
    patient_data = json.load(f)

timeline_text = ""
for event in patient_data["timeline"]:
    timeline_text += f"{event['date']} - {event['type']}: {event['content']}\n"

# Load system prompt
with open("prompts/system_prompt.txt", "r") as f:
    system_prompt = f.read()

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Ask Helixa about your health...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "system", "content": f"User health timeline:\n{timeline_text}"},
            {"role": "user", "content": user_input}
        ],
        temperature=0.3
    )

    reply = response.choices[0].message.content

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )
    with st.chat_message("assistant"):
        st.markdown(reply)
