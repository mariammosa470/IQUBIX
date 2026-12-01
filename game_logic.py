def check_answer(selected_answer, correct_answer):
    return selected_answer == correct_answer


def calculate_score(score, selected_answer, correct_answer):
    if check_answer(selected_answer, correct_answer):
        return score + 1

    return score


def calculate_percentage(score, total_questions):
    if total_questions == 0:
        return 0

    return (score / total_questions) * 100