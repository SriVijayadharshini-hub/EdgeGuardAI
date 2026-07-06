class RULEstimator:

    def estimate(self, health_score):

        if health_score >= 90:
            return "30 Days"

        elif health_score >= 80:
            return "20 Days"

        elif health_score >= 70:
            return "14 Days"

        elif health_score >= 60:
            return "7 Days"

        elif health_score >= 50:
            return "4 Days"

        else:
            return "Immediate Maintenance Required"
