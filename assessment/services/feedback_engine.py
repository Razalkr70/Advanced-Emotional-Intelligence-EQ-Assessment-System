def generate_feedback(scores):
    # Map question keys to skill titles
    question_skill_map = {
        "q1": "Self-Awareness",
        "q2": "Emotional Resilience",
        "q3": "Conflict Resolution",
        "q4": "Cultural Awareness",
        "q5": "Motivation"
    }
    
    feedback = {}
    for k, v in scores.items():
        skill = question_skill_map.get(k, k)  # Get skill title
        if v >= 75:
            feedback[k] = f"Excellent {skill} skills."
        elif v >= 60:
            feedback[k] = f"Average {skill}, room for improvement."
        else:
            feedback[k] = f"Weak {skill}, focus on development."
    return feedback
