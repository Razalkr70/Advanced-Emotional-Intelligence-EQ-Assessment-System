from django.shortcuts import render
from .services.scenario_generator import generate_scenario
from .services.question_generator import generate_questions
from .services.validator import AnswerValidator
from .services.advanced_eq_model import AdvancedEQModel

def landing(request):
    if request.method == "POST":
        age = request.POST.get("age")
        gender = request.POST.get("gender")
        profession = request.POST.get("profession")
        request.session['age'] = age
        request.session['gender'] = gender
        request.session['profession'] = profession
        scenario = generate_scenario(profession)
        request.session['scenario'] = scenario
        return render(request, 'assessment/questions.html', {
            "questions": generate_questions(scenario)
        })
    return render(request, 'assessment/landing.html')


def questions(request):
    if request.method != "POST":
        return render(request, 'assessment/error.html', {"message": "Invalid request."})
    
    # Get all answers from POST
    answers = request.POST.dict()
    answers.pop("csrfmiddlewaretoken", None)
    
    # Validate answers
    valid, error = AnswerValidator.validate(answers)
    if not valid:
        return render(request, 'assessment/error.html', {"message": error})

    age = request.session.get('age')
    gender = request.session.get('gender')
    profession = request.session.get('profession')

    # Evaluate using AdvancedEQModel
    scores, avg, level, feedback = AdvancedEQModel.evaluate(answers, age, gender, profession)

    # Map question keys to skill titles
    question_skill_map = {
        "q1": "Self-Awareness",
        "q2": "Emotional Resilience",
        "q3": "Conflict Resolution",
        "q4": "Cultural Awareness",
        "q5": "Motivation"
    }

    # Combine scores and feedback with skill titles
    result_list = [(question_skill_map.get(k, k), scores[k], feedback[k]) for k in scores.keys()]

    # Save results in session for /result/ URL
    request.session['result_list'] = result_list
    request.session['average'] = avg
    request.session['level'] = level

    # Render result page
    return render(request, 'assessment/result.html', {
        "result_list": result_list,
        "average": avg,
        "level": level,
        "scores": {question_skill_map.get(k, k): v for k, v in scores.items()}  # skill titles for chart
    })



def result(request):
    # Show result page if someone accesses /result/ directly
    result_list = request.session.get('result_list', [])
    avg = request.session.get('average', 0)
    level = request.session.get('level', '')
    scores = {k: score for k, score, fb in result_list}

    return render(request, 'assessment/result.html', {
        "result_list": result_list,
        "average": avg,
        "level": level,
        "scores": scores
    })
