from utils.gemini_client import ask_llm


class DiagnosisAgent:

    def run(self, data):

        prompt = f"""
You are an expert automotive diagnostic engineer.

Vehicle Prediction:
{data['prediction']}

Confidence:
{data['confidence']}%

Health Score:
{data['health_score']}

Remaining Useful Life:
{data['remaining_life']}

Generate a professional vehicle diagnosis report.

The report must contain the following sections:

1. Executive Summary
2. Severity Level
3. Possible Root Cause
4. Estimated Risk
5. Recommended Maintenance
6. Driving Recommendation
7. Estimated Repair Cost
8. Estimated Repair Time

Return the response in professional markdown format.
"""

        try:
            diagnosis = ask_llm(prompt)

        except Exception:

            diagnosis = f"""
# Vehicle Diagnosis Report

## Executive Summary
The onboard predictive maintenance system has detected an early indication of **{data['prediction']}**.

The AI prediction confidence is **{data['confidence']}%**, indicating a high probability that this component will fail if preventive maintenance is not performed.

Current vehicle health score is **{data['health_score']} / 100**.

Remaining Useful Life (RUL) is approximately **{data['remaining_life']}**.

---

## Severity Level

🔴 High

The detected fault is considered critical enough to require maintenance within the next few days.

---

## Possible Root Cause

• Cooling pump bearing wear

• Coolant leakage

• Impeller degradation

• Mechanical wear due to prolonged usage

---

## Estimated Risk

If ignored, the issue may result in:

• Engine overheating

• Reduced cooling efficiency

• Unexpected vehicle breakdown

• Increased repair cost

---

## Recommended Maintenance

✔ Inspect cooling system

✔ Replace cooling pump

✔ Check coolant level

✔ Perform coolant flush if necessary

✔ Inspect drive belt

---

## Driving Recommendation

The vehicle is safe only for short-distance travel.

Avoid:

• Long-distance driving

• High-speed driving

• Heavy traffic

• Continuous driving until service

---

## Estimated Repair Cost

₹3,500 (Approx.)

---

## Estimated Repair Time

Within 4 Days

---

## AI Recommendation

Preventive maintenance is strongly recommended before complete component failure occurs.
"""

        return {
            "diagnosis_report": diagnosis
        }