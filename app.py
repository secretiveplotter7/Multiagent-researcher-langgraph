import streamlit as st
from backend import create_app

st.set_page_config(page_title="Agentic Research Assistant", page_icon="🤖")

st.title("🤖 Multi-Agent Researcher")
st.markdown("Enter a topic, and a team of agents will research and write a report for you.")

# Initialize the graph in session state so it persists
if "agent_app" not in st.session_state:
    st.session_state.agent_app = create_app()

topic = st.text_input("What would you like to research?", placeholder="e.g. Future of Quantum Computing")

if st.button("Start Research"):
    if not topic:
        st.warning("Please enter a topic.")
    else:
        config = {"configurable": {"thread_id": "streamlit_user_1"}}
        inputs = {"topic": topic}
        
        with st.status("Agents are working...", expanded=True) as status:
            # We iterate through the stream to show progress
            for output in st.session_state.agent_app.stream(inputs, config=config):
                for key in output.keys():
                    st.write(f"✅ Finished step: **{key}**")
            status.update(label="Research Complete!", state="complete", expanded=False)

        # Get the final state to display the report
        final_state = st.session_state.agent_app.get_state(config)
        report = final_state.values.get("final_report", "No report generated.")

        st.divider()
        st.subheader("Final Report")
        
        # Streamlit handles Markdown beautifully
        st.markdown(report)
        
        # Download button for the report
        st.download_button("Download Report", report, file_name=f"research_{topic.replace(' ', '_')}.md")