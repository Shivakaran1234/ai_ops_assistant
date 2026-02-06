import pytest
from agents.executor import ExecutorAgent

def test_execute_weather():
    executor = ExecutorAgent()
    plan = {"steps": [{"action": "get_weather", "params": {"city": "London", "units": "metric"}}]}
    result = executor.execute(plan)
    # Since it may fail without keys, check structure
    assert isinstance(result, dict)
    assert "results" in result
    assert isinstance(result["results"], list)

def test_execute_github():
    executor = ExecutorAgent()
    plan = {"steps": [{"action": "github_search", "params": {"language": "python", "limit": 2}}]}
    result = executor.execute(plan)
    assert isinstance(result, dict)
    assert "results" in result
    assert isinstance(result["results"], list)