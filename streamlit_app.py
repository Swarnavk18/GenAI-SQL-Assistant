import streamlit as st
import requests
import pandas as pd

# ---------------------------------
# Page Config
# ---------------------------------

st.set_page_config(
    page_title="GenAI SQL Assistant",
    page_icon="🤖",
    layout="wide"
)

# ---------------------------------
# Load Dashboard Stats
# ---------------------------------

try:

    stats = requests.get(
        "http://127.0.0.1:8000/stats"
    ).json()

except:

    stats = {
        "employees": 0,
        "departments": 0,
        "projects": 0,
        "attendance": 0
    }

# ---------------------------------
# Session State
# ---------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = []

# ---------------------------------
# Header
# ---------------------------------

st.title("🤖 GenAI SQL Assistant")
st.caption(
    "Ask questions about employees, departments, projects and attendance."
)

# ---------------------------------
# Dashboard Metrics
# ---------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Employees",
        stats["employees"]
    )

with col2:
    st.metric(
        "Departments",
        stats["departments"]
    )

with col3:
    st.metric(
        "Projects",
        stats["projects"]
    )

with col4:
    st.metric(
        "Attendance",
        stats["attendance"]
    )

st.divider()

# ---------------------------------
# Sidebar
# ---------------------------------

with st.sidebar:

    st.header("System Status")

    st.success("FastAPI Connected")

    st.markdown("---")

    st.subheader("Conversation")

    st.write(
        f"Messages: {len(st.session_state.messages)}"
    )

    if st.button("🗑 Clear Chat"):

        st.session_state.messages = []
        st.rerun()

    st.markdown("---")

    st.subheader("Recent Questions")

    user_questions = [
        msg["content"]
        for msg in st.session_state.messages
        if msg["role"] == "user"
    ]

    for q in reversed(user_questions[-10:]):

        st.write(f"• {q}")

# ---------------------------------
# Display Chat History
# ---------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if "sql" in message:

            with st.expander(
                "Generated SQL"
            ):

                st.code(
                    message["sql"],
                    language="sql"
                )

        if "data" in message:

            with st.expander(
                "Database Result"
            ):

                df = pd.DataFrame(
                    message["data"]
                )

                st.dataframe(
                    df,
                    use_container_width=True
                )

# ---------------------------------
# Chat Input
# ---------------------------------

user_question = st.chat_input(
    "Ask a question about your company database..."
)

# ---------------------------------
# Process Question
# ---------------------------------

if user_question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_question
        }
    )

    with st.chat_message("user"):

        st.markdown(user_question)

    try:

        response = requests.post(
            "http://127.0.0.1:8000/ask",
            json={
                "question": user_question,
                "history": st.session_state.messages
            }
        )

        response.raise_for_status()

        result = response.json()

        answer = result.get(
            "answer",
            "No answer returned."
        )

        sql_query = result.get(
            "sql_query",
            ""
        )

        data = result.get(
            "result",
            []
        )

        with st.chat_message("assistant"):

            st.markdown(answer)

            if sql_query:

                with st.expander(
                    "Generated SQL"
                ):

                    st.code(
                        sql_query,
                        language="sql"
                    )

            if data:

                with st.expander(
                    "Database Result"
                ):

                    df = pd.DataFrame(data)

                    st.dataframe(
                        df,
                        use_container_width=True
                    )

                    st.download_button(
                        label="⬇ Download CSV",
                        data=df.to_csv(
                            index=False
                        ),
                        file_name="query_result.csv",
                        mime="text/csv"
                    )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer,
                "sql": sql_query,
                "data": data
            }
        )

    except Exception as e:

        error_message = f"Error: {str(e)}"

        with st.chat_message("assistant"):

            st.error(error_message)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": error_message
            }
        )