from dotenv import load_dotenv
from agents.planner import PlannerAgent
from agents.executor import ExecutorAgent
from agents.verifier import VerifierAgent

load_dotenv()

def main():
    print("=== AI Operations Assistant ===")
    user_input = input("Enter your task: ")

    planner = PlannerAgent()
    executor = ExecutorAgent()
    verifier = VerifierAgent()

    plan = planner.create_plan(user_input)
    print("\nPlan:\n", plan)

    results = executor.execute(plan)
    print("\nExecution Results:\n", results["results"])
    print(f"API Calls: {results['api_calls']}, Estimated Cost: ${results['estimated_cost']}")

    final_output = verifier.verify(results["results"])
    print("\nFinal Output:\n", final_output)

if __name__ == "__main__":
    main()
