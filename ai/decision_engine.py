class DecisionEngine:

    def decide(self, score):

        percentage = score * 100

        if percentage >= 90:

            return "GENUINE"

        elif percentage >= 75:

            return "REVIEW"

        else:

            return "SUSPICIOUS"