
from app.llm import chat
from app.schema import get_schema_text


def generate_sql(question):
    schema = get_schema_text()

    messages = [
        {
            "role": "system",
            "content": f"""
You are an expert SQL assistant.

Your job is to convert English questions into SQLite SQL queries.

Here is the database structure:

{schema}

Rules:
- Generate only SELECT queries.
- Use only tables and columns that exist in the schema.
- Return only the SQL query.
- Do not explain your answer.
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]

    return chat(messages)


if __name__ == "__main__":
    question = "Show me the top 5 customers who spent the most money."
    sql = generate_sql(question)

    print("Generated SQL:")
    print(sql)
