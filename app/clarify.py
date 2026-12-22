
import json

from app.llm import chat
from app.schema import get_schema_text


def check_ambiguity(question):

    # Step 1: Rule-based ambiguity detection
    question_lower = question.lower()

    ambiguous_terms = [
        "popular",
        "best",
        "successful",
        "performing well",
        "important",
        "good"
    ]

    measurable_terms = [
        "revenue",
        "sales",
        "purchases",
        "purchase count",
        "number of orders",
        "number of albums",
        "play count",
        "most played",
        "highest spending",
        "longest",
        "shortest"
    ]

    for term in ambiguous_terms:

        if term in question_lower:

            has_metric = any(
                metric in question_lower
                for metric in measurable_terms
            )

            if not has_metric:
                return {
                    "is_ambiguous": True,
                    "reason": f"The term '{term}' has multiple possible meanings.",
                    "interpretations": [
                        "Highest number of purchases or orders",
                        "Highest revenue or sales",
                        "Most frequent plays or activity"
                    ],
                    "clarification_question":
                        f"What specific metric do you mean by '{term}'?"
                }

    # Step 2: Ask AI to check remaining questions
    schema = get_schema_text()

    messages = [
        {
            "role": "system",
            "content": f"""
You are an assistant that detects ambiguity in database questions.

Database schema:

{schema}

Decide whether the user's question is clear enough
to generate an SQL query.

If ambiguous:
- Set is_ambiguous to true.
- Explain what is unclear.
- Provide at least two possible interpretations.
- Ask one clarification question.

If clear:
- Set is_ambiguous to false.
- Return an empty reason.
- Return an empty interpretations list.
- Return an empty clarification_question.

Do not guess the user's intended meaning.

Return JSON only.
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]

    response = chat(
        messages,
        json_schema={
            "type": "object",
            "properties": {
                "is_ambiguous": {"type": "boolean"},
                "reason": {"type": "string"},
                "interpretations": {
                    "type": "array",
                    "items": {"type": "string"}
                },
                "clarification_question": {"type": "string"}
            },
            "required": [
                "is_ambiguous",
                "reason",
                "interpretations",
                "clarification_question"
            ]
        }
    )

    return json.loads(response)


if __name__ == "__main__":

    question = "Show me the most popular tracks."

    result = check_ambiguity(question)

    print("\nClarification Result:")
    print(json.dumps(result, indent=4))


