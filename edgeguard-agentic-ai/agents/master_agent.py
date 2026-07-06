from agents.diagnosis_agent import DiagnosisAgent
from agents.customer_agent import CustomerAgent
from agents.scheduling_agent import SchedulingAgent
from agents.manufacturing_agent import ManufacturingAgent
from agents.ueba_agent import UEBAAgent


class MasterAgent:

    def __init__(self):
        self.diagnosis = DiagnosisAgent()
        self.customer = CustomerAgent()
        self.schedule = SchedulingAgent()
        self.manufacturing = ManufacturingAgent()
        self.ueba = UEBAAgent()

    def orchestrate(self, data):

        print("\n========================================")
        print("🚀 EdgeGuard AI Master Agent Started")
        print("========================================\n")

        result = data.copy()

        try:
            print("🔍 Step 1: Running Diagnosis Agent...")
            diagnosis = self.diagnosis.run(result)
            result.update(diagnosis)
            print("✅ Diagnosis Agent Completed\n")

            print("📢 Step 2: Running Customer Engagement Agent...")
            customer = self.customer.run(result)
            result.update(customer)
            print("✅ Customer Agent Completed\n")

            print("📅 Step 3: Running Scheduling Agent...")
            schedule = self.schedule.run(result)
            result.update(schedule)
            print("✅ Scheduling Agent Completed\n")

            print("🏭 Step 4: Running Manufacturing Agent...")
            manufacturing = self.manufacturing.run(result)
            result.update(manufacturing)
            print("✅ Manufacturing Agent Completed\n")

            print("🛡️ Step 5: Running UEBA Security Agent...")
            security = self.ueba.run(result)
            result.update(security)
            print("✅ UEBA Agent Completed\n")

            print("🎉 All Agents Executed Successfully!")
            print("========================================\n")

            return result

        except Exception as e:

            print("❌ Workflow Failed")
            print("Reason:", e)

            return {
                "status": "Failed",
                "error": str(e)
            }