
import streamlit as st
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

st.set_page_config(
    page_title="Multi-Model AI Chat",
    page_icon="🤖"
)

st.title("🤖 Multi-Model AI Chat")
st.caption("HAMK – Assignment 13")

# Käytettävissä olevat kielimallit
MODELS = {
    "Qwen": "Qwen/Qwen2.5-0.5B-Instruct",
    "SmolLM2": "HuggingFaceTB/SmolLM2-360M-Instruct"
}

# Kielimallin valinta
selected_model = st.sidebar.selectbox(
    "Select AI model",
    list(MODELS.keys())
)

st.sidebar.info("Running locally on CPU")

# Kielimallin lataaminen
@st.cache_resource(max_entries=1)
def load_model(model_name):
    tokenizer = AutoTokenizer.from_pretrained(model_name)

    model = AutoModelForCausalLM.from_pretrained(
        model_name
    )

    model.eval()

    return tokenizer, model

# Tekoälyn vastauksen muodostaminen
def generate_reply(messages, model_name):
    tokenizer, model = load_model(model_name)

    text = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )

    inputs = tokenizer(
        text,
        return_tensors="pt"
    )

    with torch.inference_mode():
        outputs = model.generate(
            **inputs,
            max_new_tokens=100,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id
        )

    response = tokenizer.decode(
        outputs[0][inputs["input_ids"].shape[1]:],
        skip_special_tokens=True
    )

    return response.strip()

# Keskusteluhistorian alustaminen
if "messages" not in st.session_state:
    st.session_state.messages = []

# Keskusteluhistorian tyhjentäminen
if st.sidebar.button("Clear chat"):
    st.session_state.messages = []
    st.rerun()

# Aikaisempien viestien näyttäminen
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Käyttäjän viesti
if prompt := st.chat_input("Ask something..."):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):

        try:
            with st.spinner("Generating response..."):
                reply = generate_reply(
                    st.session_state.messages,
                    MODELS[selected_model]
                )

            st.write(reply)

            st.session_state.messages.append({
                "role": "assistant",
                "content": reply
            })

        except Exception as error:
            st.error(f"AI error: {error}")
