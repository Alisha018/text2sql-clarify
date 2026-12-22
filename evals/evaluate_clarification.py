
import json

from app.clarify import check_ambiguity


def evaluate():

    # Load our test questions
    with open("evals/test_questions.json", "r") as file:
        test_questions = json.load(file)

    total = len(test_questions)

    correct = 0
    true_positive = 0
    false_positive = 0
    false_negative = 0
    true_negative = 0

    print("\nStarting Clarification Evaluation...\n")

    for item in test_questions:

        question = item["question"]
        expected = item["type"]

        # Ask AI whether the question is ambiguous
        result = check_ambiguity(question)

        predicted = (
            "ambiguous"
            if result["is_ambiguous"]
            else "clear"
        )

        # Compare prediction with expected result
        if predicted == expected:
            correct += 1

        if expected == "ambiguous" and predicted == "ambiguous":
            true_positive += 1

        elif expected == "clear" and predicted == "ambiguous":
            false_positive += 1

        elif expected == "ambiguous" and predicted == "clear":
            false_negative += 1

        elif expected == "clear" and predicted == "clear":
            true_negative += 1

        print(f"Question: {question}")
        print(f"Expected: {expected}")
        print(f"Predicted: {predicted}")

        # Display details if the prediction is incorrect
        if predicted != expected:
            print("INCORRECT PREDICTION")
            print("AI Reason:", result["reason"])
            print("AI Interpretations:", result["interpretations"])
            print(
                "Clarification Question:",
                result["clarification_question"]
            )

        print("-" * 50)

    # Calculate evaluation metrics
    accuracy = correct / total if total else 0

    precision = (
        true_positive / (true_positive + false_positive)
        if (true_positive + false_positive) else 0
    )

    recall = (
        true_positive / (true_positive + false_negative)
        if (true_positive + false_negative) else 0
    )

    print("\n========== EVALUATION RESULTS ==========")

    print(f"Total Questions: {total}")
    print(f"Correct Predictions: {correct}")

    print(f"\nAccuracy: {accuracy:.2%}")
    print(f"Precision: {precision:.2%}")
    print(f"Recall: {recall:.2%}")

    print("\nConfusion Matrix:")
    print(f"True Positives: {true_positive}")
    print(f"False Positives: {false_positive}")
    print(f"False Negatives: {false_negative}")
    print(f"True Negatives: {true_negative}")


if __name__ == "__main__":
    evaluate()


