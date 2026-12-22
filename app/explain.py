
from app.llm import chat


def explain_results(question, sql, columns, rows):

    # Convert query results into readable text
    results = []

    for row in rows:
        results.append(dict(zip(columns, row)))

    messages = [
        {
            "role": "system",
            "content": """
You are a helpful data analyst.

Your job is to explain SQL query results in simple,
easy-to-understand English.

Rules:
- Explain what the results tell us.
- Highlight important findings.
- Mention relevant numbers.
- Do not invent information.
- Only use the data provided.
- Keep the explanation concise.
"""
        },
        {
            "role": "user",
            "content": f"""
Original question:
{question}

SQL query:
{sql}

Query results:
{results}

Explain these results in simple English.
"""
        }
    ]

    explanation = chat(messages)

    return explanation


if __name__ == "__main__":

    question = "Show me the top 5 customers who spent the most money."

    sql = """
    SELECT Customer.CustomerId, FirstName, LastName,
    SUM(Invoice.Total) AS TotalSpent
    FROM Customer
    JOIN Invoice ON Customer.CustomerId = Invoice.CustomerId
    GROUP BY Customer.CustomerId, FirstName, LastName
    ORDER BY TotalSpent DESC
    LIMIT 5;
    """

    columns = ["CustomerId", "FirstName", "LastName", "TotalSpent"]

    rows = [
        (6, "Helena", "Holý", 49.62),
        (26, "Richard", "Cunningham", 47.62),
        (57, "Luis", "Rojas", 46.62)
    ]

    result = explain_results(question, sql, columns, rows)

    print("\nAI Explanation:")
    print(result)
