# AI-Powered Text-to-SQL Assistant with Clarification Engine

An AI-powered application that converts natural language questions into SQL queries, detects ambiguous requests, executes safe queries against a SQLite database, and explains the results in simple English.

## Project Overview

Querying databases traditionally requires knowledge of SQL. This project makes database interaction easier by allowing users to ask questions in everyday English.

The system uses a locally running Large Language Model (LLM) through Ollama to generate SQL queries and explain database results.

When a user's question is ambiguous, the application asks for clarification before generating a query.

## Key Features

- **Natural Language to SQL:** Converts English questions into SQLite queries using an LLM.
- **Ambiguity Detection:** Identifies unclear questions and asks users to clarify their intended meaning.
- **SQL Safety Validation:** Uses SQLGlot to validate queries and restrict execution to SELECT statements.
- **Read-Only Database Access:** Executes queries using SQLite read-only mode.
- **SQL Error Correction:** Attempts to repair invalid SQL queries using database error feedback.
- **AI-Powered Result Explanation:** Converts query results into understandable English.
- **Interactive Web Interface:** Provides a user-friendly interface using Streamlit.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Ollama | Local LLM execution |
| Qwen 2.5 (3B) | SQL generation and explanations |
| SQLite | Database |
| SQLGlot | SQL parsing and validation |
| Streamlit | Web interface |
| Pytest | Testing |

## System Architecture

1. User enters a question in natural language.
2. Clarification engine checks whether the question is ambiguous.
3. LLM generates an SQL query.
4. SQLGlot validates the generated query.
5. Query executes against the read-only SQLite database.
6. If execution fails, the LLM attempts to repair the SQL.
7. The LLM explains the query results in simple English.
8. Results are displayed through the Streamlit interface.

## Project Structure

```text
text2sql-clarify/
│
├── app/
│   ├── __init__.py
│   ├── db.py
│   ├── schema.py
│   ├── llm.py
│   ├── generate.py
│   ├── clarify.py
│   ├── safety.py
│   ├── explain.py
│   └── pipeline.py
│
├── data/
│   └── chinook.db
│
├── evals/
│   ├── evaluate_clarification.py
│   └── test_questions.json
│
├── tests/
│   └── test_safety.py
│
├── ui/
│   └── streamlit_app.py
│
├── requirements.txt
└── .gitignore
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/Alisha018/text2sql-clarify.git
cd text2sql-clarify
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama and download the model

Install Ollama from https://ollama.com/

Then run:

```bash
ollama pull qwen2.5:3b
```

Make sure the Ollama service is running.

### 5. Launch the application

```bash
streamlit run ui/streamlit_app.py
```

Open the local URL displayed in your terminal.

## Example Questions

**Clear question:**

"Show me the top 5 customers who spent the most money."

The application generates SQL, executes it, displays the five highest-spending customers, and explains the results.

**Ambiguous question:**

"Show me the best customers."

The application asks the user which metric they mean, such as highest spending, highest number of purchases, or most frequent activity.

## Testing

Run the SQL safety tests:

```bash
python -m pytest tests/test_safety.py -v
```

Run the clarification evaluation:

```bash
python -m evals.evaluate_clarification
```

The current clarification evaluation uses a small manually labelled dataset of 10 questions. It achieved 100% accuracy on that dataset; this result should not be interpreted as a guarantee of real-world accuracy.

## Future Improvements

- Expand clarification evaluation with a larger and more diverse dataset.
- Improve SQL validation and security testing.
- Support additional databases.
- Improve the user interface and result visualizations.
- Add conversation history and follow-up questions.
- Improve handling of complex natural language queries.

## Author

**Alisha Khwaja**

GitHub: https://github.com/Alisha018