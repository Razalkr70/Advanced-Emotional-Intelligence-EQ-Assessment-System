class EQScoring:
    @staticmethod
    def normalize(scores, age=None, gender=None, profession=None):
        # Demographic adjustment (simple example)
        factor = 1
        if gender == "Male":
            factor = 1
        elif gender == "Female":
            factor = 1
        # can adjust based on profession etc.
        normalized = {k: min(int(v*factor), 100) for k,v in scores.items()}
        average = sum(normalized.values())/len(normalized)
        if average >= 75:
            level = "High EQ"
        elif average >= 60:
            level = "Average EQ"
        else:
            level = "Low EQ"
        return normalized, round(average,2), level
