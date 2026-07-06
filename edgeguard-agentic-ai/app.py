import requests
from fastapi import FastAPI

from agents.master_agent import MasterAgent

app = FastAPI()

master = MasterAgent()


@app.post("/orchestrate")
def orchestrate():

    try:

        response = requests.post(
            "http://127.0.0.1:8001/predict"
        )

        data = response.json()

    except Exception as e:

        return {

            "status": "Failed",

            "error": f"Unable to connect to Edge AI Backend: {e}"

        }

    result = master.orchestrate(data)

    return result