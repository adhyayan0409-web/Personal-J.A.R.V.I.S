
import streamlit as st
import pandas as pd

from agent import create_agent, ask_jarvis
from database import get_report, get_records, get_today

st.set_page_config(
    page_title="JARVIS AI",
    page_icon="🤖",
    layout="wide"
)

# Initialize session memory

if "agent" not in st.session_state:
    st.session_state.agent = create_agent()

if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar

with st.sidebar:

    st.title("🤖 JARVIS")
    st.caption("Personal AI Assistant v1.0")

    st.write("Date:", get_today())

    st.divider()

    st.subheader("Quick commands")

    st.code("How productive was I today?")
    st.code("Show my weekly report.")
    st.code("Suggest a plan for tomorrow.")

    st.divider()

    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.session_state.agent = create_agent()
        st.rerun()

    st.caption(
        "Clearing conversation does not delete habits."
    )

# Main heading

st.title("J.A.R.V.I.S.")
st.caption(
    "Your personal AI productivity and accountability agent"
)

# Tabs

chat_tab, dashboard_tab, history_tab = st.tabs([
    "AI Assistant",
    "Dashboard",
    "Habit History"
])

# Chat interface

with chat_tab:

    if not st.session_state.messages:

        with st.chat_message("assistant"):
            st.write(
                "Hello Adhyayan! I'm JARVIS. "
                "Tell me what you accomplished today, "
                "or ask me about your productivity."
            )

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.write(message["content"])

    prompt = st.chat_input("Ask JARVIS anything...")

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):

            with st.spinner("JARVIS is thinking..."):

                try:
                    answer = ask_jarvis(
                        st.session_state.agent,
                        prompt
                    )

                except Exception:
                    answer = (
                        "The request could not be completed. "
                        "Check your habit history before "
                        "retrying, as some actions may "
                        "already have been saved."
                    )

                st.write(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

# Dashboard

with dashboard_tab:

    st.subheader("Productivity Overview")

    period = st.selectbox(
        "Reporting period",
        ["Today", "Last 7 days", "Last 30 days"]
    )

    days = {
        "Today": 1,
        "Last 7 days": 7,
        "Last 30 days": 30
    }[period]

    report = get_report(days)

    total = report["total_minutes"]

    hours = total // 60
    minutes = total % 60

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Activities logged",
        report["activities_logged"]
    )

    col2.metric(
        "Time invested",
        f"{hours}h {minutes}m"
    )

    col3.metric(
        "Unique activities",
        len(report["breakdown"])
    )

    st.divider()

    if report["breakdown"]:

        chart_data = pd.DataFrame({
            "Activity": list(
                report["breakdown"].keys()
            ),
            "Minutes": list(
                report["breakdown"].values()
            )
        })

        st.subheader("Activity breakdown")

        st.bar_chart(
            chart_data.set_index("Activity")
        )

    else:
        st.info("No activities recorded yet.")

# Habit history

with history_tab:

    st.subheader("Your Habit Records")

    records = get_records(30)

    if records:

        df = pd.DataFrame(records)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        csv = df.to_csv(index=False)

        st.download_button(
            label="Download habit history",
            data=csv,
            file_name="jarvis_habits.csv",
            mime="text/csv"
        )
    else:
        st.info("Your habit history will appear here.")