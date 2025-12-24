class AnswerValidator:
    @staticmethod
    def validate(answers):
        for k, text in answers.items():
            if not text or len(text.split()) < 10:
                return False, f"Answer for {k} must be at least 10 words."
        return True, None
