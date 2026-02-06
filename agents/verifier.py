from llm.hf_client import HFClient
from typing import Dict, List

class VerifierAgent:
    def __init__(self):
        self.llm = HFClient()

    def _build_prompt(self, results: List[Dict]) -> str:
        system_instruction = "You are a verifier agent. Your task is to summarize execution results concisely and informatively, highlighting key data points."
        
        examples = """
Example 1:
Results: [{'github': [{'name': 'repo1', 'stars': 100}]}]
Summary: Retrieved 1 GitHub repository with 100 stars.

Example 2:
Results: [{'weather': {'city': 'London', 'temperature': 15, 'condition': 'Cloudy'}}]
Summary: Weather in London: 15°C, Cloudy.
"""
        
        user_input = f"Results: {results}\n\nProvide a brief summary:"
        
        return f"{system_instruction}\n\n{examples}\n\n{user_input}"

    def verify(self, results: List[Dict]) -> Dict:
        if not results:
            return {"status": "error", "message": "No results returned"}

        # Check for errors
        has_errors = any("error" in str(r) for r in results)
        if has_errors:
            summary = "Errors occurred during execution. Check API keys or inputs."
        else:
            # Use LLM for dynamic summarization with structured prompt
            prompt = self._build_prompt(results)
            try:
                summary = self.llm.generate(prompt, max_tokens=100).strip()
            except Exception:
                summary = "Data retrieved successfully."
                for result in results:
                    if "github" in result:
                        summary += f" Found {len(result['github'])} repositories."
                    if "weather" in result:
                        w = result["weather"]
                        summary += f" Weather in {w['city']}: {w['temperature']}°{w['units'][0]}, {w['condition']}."

        return {
            "status": "success" if not has_errors else "partial",
            "summary": summary,
            "data": results
        }
