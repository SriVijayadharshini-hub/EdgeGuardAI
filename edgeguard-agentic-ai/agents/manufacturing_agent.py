from utils.gemini_client import ask_llm


class ManufacturingAgent:

    def run(self, data):

        return {

            "manufacturing": {

                "affected_component": "Cooling Pump",

                "failure_trend": "Recurring Issue Detected",

                "affected_vehicles": 183,

                "root_cause": "Supplier Batch C",

                "recommended_actions": [

                    "Inspect coolant pump assembly",

                    "Improve supplier quality inspection",

                    "Increase endurance testing",

                    "Monitor warranty claims"

                ]

            }

        }