from utils.gemini_client import ask_llm

class CustomerAgent:

    def run(self, data):

        message = f"""
Dear Customer,

Our EdgeGuard AI system has detected an early indication of

{data['prediction']}.

Current Health Score : {data['health_score']}%

Prediction Confidence : {data['confidence']}%

Recommended Service Time :
Within {data['remaining_life']}.

Your vehicle is safe for short-distance travel.

Please schedule a service appointment to avoid unexpected breakdown.

Thank you,
EdgeGuard AI
"""

        return {
            "customer_message": message
        }