import streamlit as st
from rag import ask_rag


st.set_page_config(
   page_title="RAG CHATBOT",
   page_icon="🤖"
)
st.title("🤖RAG Chatbot")

uploaded_file = st.file_uploader(
    "Upload PDF",
    type="pdf"

)
if uploaded_file:
  with open(
    uploaded_file.name,
    "wb"
  )as f:
    f.write(
      uploaded_file.getbuffer()
    )
  st.success(
    "PDF uploaded"
  )
  st.write(
    f"Using: {uploaded_file.name}"
)
if "messages" not in st.session_state:
  st.session_state.messages=[]

for message in st.session_state.messages:
  with st.chat_message(
    message["role"]
  ):
    st.write(
      message["content"]
    )
st.write("Ask questions from your PDFs")
question=st.chat_input(
    "Ask something...."
)

if question:
    vague = [

    "explain more",

    "more",

    "tell me more",

    "expand"

]


    if (
    question.lower() in vague
    and
    len(
        st.session_state.messages
    ) >= 2
):

        previous = (
        st.session_state.messages[-2]
        ["content"]
    )

        question = (
            previous
            + " "
            + question
        )

    st.session_state.messages.append(
       {
          "role":"user",
          "content":question
       }
    )
    with st.chat_message("user"):
      st.write(question)

    answer,chunks=ask_rag(
     question
   )
    st.session_state.messages.append(
       {
            "role":"assistant",

            "content":answer
        }

    )

    with st.chat_message("assistant"):
      st.write(answer)
   
      with st.expander(
     "View Retrieved Chunks"
   ):

        for chunk in chunks:
          st.write(
          chunk.page_content
          )
          st.write("------")