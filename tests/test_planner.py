import pytest
from agents.planner import PlannerAgent

def test_extract_city():
    planner = PlannerAgent()
    assert planner.extract_city("weather in London") == "London"
    assert planner.extract_city("temperature of germany") == "Berlin"
    assert planner.extract_city("no city") is None

def test_create_plan_weather():
    planner = PlannerAgent()
    plan = planner.create_plan("what is the weather in Paris")
    assert plan["steps"][0]["action"] == "get_weather"
    assert plan["steps"][0]["params"]["city"] == "Paris"

def test_create_plan_github():
    planner = PlannerAgent()
    plan = planner.create_plan("show me top 5 javascript repos")
    assert plan["steps"][0]["action"] == "github_search"
    assert plan["steps"][0]["params"]["query"] == "language:javascript"
    assert plan["steps"][0]["params"]["limit"] == 5