import asyncio
import logging
from typing import List, Dict
from tools.github_tool import GitHubTool
from tools.weather_tool import WeatherTool

logger = logging.getLogger(__name__)

logger = logging.getLogger(__name__)

class ExecutorAgent:
    def __init__(self):
        self.api_call_count = 0
        self.estimated_cost = 0.0  # In USD, rough estimate

    async def execute_step(self, step: Dict) -> Dict:
        action = step["action"]
        params = step["params"]
        try:
            if action == "github_search":
                result = GitHubTool.search(**params)
                self.api_call_count += 1
                self.estimated_cost += 0.001  # Rough estimate for GitHub API
                logger.info(f"GitHub API call: {params}")
                return {"github": result}
            elif action == "get_weather":
                result = WeatherTool.get_weather(**params)
                self.api_call_count += 1
                self.estimated_cost += 0.0001  # Rough estimate for Weather API
                logger.info(f"Weather API call: {params}")
                return {"weather": result}
        except Exception as e:
            logger.error(f"Error in {action}: {e}")
            return {"error": f"Failed to execute {action}: {str(e)}"}

    async def execute_async(self, plan: Dict) -> List[Dict]:
        tasks = [self.execute_step(step) for step in plan["steps"]]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        # Handle exceptions
        processed_results = []
        for res in results:
            if isinstance(res, Exception):
                processed_results.append({"error": str(res)})
            else:
                processed_results.append(res)
        return processed_results

    def execute(self, plan: Dict) -> Dict:
        # Run async execution
        results = asyncio.run(self.execute_async(plan))
        return {
            "results": results,
            "api_calls": self.api_call_count,
            "estimated_cost": round(self.estimated_cost, 4)
        }
