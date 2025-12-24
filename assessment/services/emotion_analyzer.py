from transformers import pipeline

sentiment_pipeline = pipeline("sentiment-analysis")

class EmotionAnalyzer:
    @staticmethod
    def analyze(answers):
        results = {}
        for k, text in answers.items():
            res = sentiment_pipeline(text)[0]
            # Convert sentiment to numeric score
            score = res['score']*100 if res['label']=="POSITIVE" else (100-res['score']*100)
            results[k] = round(score, 2)
        return results
