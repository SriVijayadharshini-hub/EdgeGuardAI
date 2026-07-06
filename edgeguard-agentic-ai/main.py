import json

from agents.master_agent import MasterAgent


with open("data/prediction.json") as file:

    prediction = json.load(file)


master = MasterAgent()

result = master.orchestrate(prediction)


print("\n========= EDGEGUARD AI =========\n")

for key,value in result.items():

    print(key,":",value)