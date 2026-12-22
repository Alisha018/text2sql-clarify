
from app.generate import generate_sql
from app.safety import check_sql
from app.db import run_query
from app.llm import chat
from app.schema import get_schema_text
from app.clarify import check_ambiguity
from app.explain import explain_results


def run_pipeline(question):

    # Step 1: Check whether the question is ambiguous
    clarification = check_ambiguity(question)

    if clarification["is_ambiguous"]:
        return {
            "success": False,
            "needs_clarification": True,
            "clarification_question": clarification["clarification_question"],
            "interpretations": clarification["interpretations"]
        }

    # Step 2: Generate SQL
    sql = generate_sql(question)

    # Maximum 2 repair attempts (3 total attempts)
    for attempt in range(3):

        print(f"\nAttempt {attempt + 1}")
        print("Generated SQL:")
        print(sql)

        # Step 3: Check SQL safety
        if not check_sql(sql):
            return {
                "success": False,
                "needs_clarification": False,
                "error": "Unsafe SQL query blocked."
            }

        # Step 4: Execute SQL
        try:
            columns, rows = run_query(sql)

            # Step 5: Explain the query results
            explanation = explain_results(
                question,
                sql,
                columns,
                rows
            )

            return {
                "success": True,
                "needs_clarification": False,
                "sql": sql,
                "columns": columns,
                "rows": rows,
                "explanation": explanation
            }

        except Exception as e:

            error = str(e)
            print("SQL Error:", error)

            # Stop after 2 repair attempts
            if attempt == 2:
                return {
                    "success": False,
                    "needs_clarification": False,
                    "sql": sql,
                    "error": error
                }

            # Step 6: Ask AI to repair incorrect SQL
            messages = [
                {
                    "role": "system",
                    "content": f"""
You are an expert SQLite assistant.

Here is the actual database schema:

{get_schema_text()}

Fix the SQL query using ONLY the tables and columns
provided in this schema.

Rules:
- Generate only valid SQLite SELECT queries.
- Never invent table names or column names.
- Use only existing tables and columns.
- Return ONLY the SQL query.
- Do not include explanations or Markdown.
"""
                },
                {
                    "role": "user",
                    "content": f"""
Original question: {question}

Incorrect SQL:
{sql}

Database error:
{error}

Please correct the SQL query.
"""
                }
            ]

            sql = chat(messages).strip()


if __name__ == "__main__":

    question = "Show me the top 5 customers who spent the most money."

    result = run_pipeline(question)

    print("\nFinal Result:")
    print(result)

