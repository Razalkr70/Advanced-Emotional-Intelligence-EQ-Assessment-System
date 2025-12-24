from .emotion_analyzer import EmotionAnalyzer
from .eq_scoring import EQScoring
from .feedback_engine import generate_feedback

class AdvancedEQModel:
    @staticmethod
    def evaluate(answers, age=None, gender=None, profession=None):
        emotion_scores = EmotionAnalyzer.analyze(answers)
        category_scores, avg, level = EQScoring.normalize(emotion_scores, age, gender, profession)
        feedback = generate_feedback(category_scores)
        return category_scores, avg, level, feedback
