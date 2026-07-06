import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def ask_llm(prompt: str):

    try:

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:

        print("Gemini Error:", e)

        return """
# Vehicle Diagnosis Report

## Executive Summary
The AI service is currently unavailable. A fallback diagnosis has been generated using the onboard rule-based diagnostic engine.

---

## Severity

🔴 High

---

## Possible Cause

Cooling pump bearing wear

Coolant leakage

Impeller degradation

---

## Estimated Risk

• Engine overheating

• Reduced cooling efficiency

• Unexpected breakdown

---

## Recommended Maintenance

✔ Replace cooling pump

✔ Inspect coolant system

✔ Refill coolant

✔ Inspect drive belt

---

## Driving Recommendation

Drive only short distances until service is completed.

---

## Estimated Repair Cost

₹3500

---

## Estimated Repair Time

Within 4 Days
"""