
import streamlit as st
import sys
import os

# Connect the UI to our main project
sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from app.pipeline import run_pipeline

# Page settings
st.set_page_config(
    page_title="Text-to-SQL AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# Application heading
st.title("🤖 Text-to-SQL AI Assistant")

st.write(
    "Ask questions about your database in simple English. "
    "AI will generate SQL, execute it, and explain the results."
)

st.divider()

# User input
question = st.text_input(
    "Enter your question:",
    placeholder="Show me the top 5 customers who spent the most money."
)

# Generate answer
if st.button("Generate Answer"):

    if not question.strip():
        st.warning("Please enter a question.")

    else:

        with st.spinner("AI is processing your question..."):

            result = run_pipeline(question)

        if result["needs_clarification"]:

            st.warning("Your question needs clarification.")

            st.write(result["clarification_question"])

            for item in result["interpretations"]:
                st.write("- " + item)

        elif not result["success"]:

            st.error(result.get("error", "Something went wrong."))

        else:

            st.success("Query executed successfully!")

            # Show SQL
            st.subheader("Generated SQL")
            st.code(result["sql"], language="sql")

            # Show results
            st.subheader("Query Results")

            table_data = [
                dict(zip(result["columns"], row))
                for row in result["rows"]
            ]

            st.dataframe(
                table_data,
                use_container_width=True
            )

            # Show explanation
            st.subheader("AI Explanation")
            st.write(result["explanation"])
