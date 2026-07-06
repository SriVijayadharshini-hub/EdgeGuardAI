import json


class SchedulingAgent:

    def run(self, data):

        # Read available service centers
        with open("data/service_centers.json", "r") as file:
            centers = json.load(file)

        # Select the first service center
        selected_center = centers[0]

        # Select the earliest available slot
        selected_slot = selected_center["available_slots"][0]

        return {

            "appointment": {

                "service_center": selected_center["service_center"],

                "city": selected_center["city"],

                "slot": selected_slot,

                "status": "Confirmed"

            }

        }