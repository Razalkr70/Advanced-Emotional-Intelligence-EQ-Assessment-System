import random

SCENARIOS = {
    "IT": [
        "Your project deadline is moved up unexpectedly and your team is stressed.",
        "A critical bug appears in production and clients are unhappy."
    ],
    "Healthcare": [
        "A patient suddenly deteriorates and you must make quick decisions.",
        "You are handling multiple emergency cases at once."
    ],
    "Student": [
        "You have exams tomorrow but assignments are pending.",
        "You must present in class but feel unprepared."
    ],
    "Manager": [
        "Team conflicts arise during an important project.",
        "You need to deliver results while maintaining team morale."
    ]
}

def generate_scenario(profession):
    if profession in SCENARIOS:
        return random.choice(SCENARIOS[profession])
    return "You face a general challenging situation relevant to your work."
