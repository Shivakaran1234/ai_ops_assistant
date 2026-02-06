import pytest
from agents.verifier import VerifierAgent

def test_verify_success():
    verifier = VerifierAgent()
    results = [{"weather": {"city": "London", "temperature": 15, "condition": "cloudy", "units": "Celsius"}}]
    output = verifier.verify(results)
    assert output["status"] == "success"
    assert "London" in output["summary"]

def test_verify_error():
    verifier = VerifierAgent()
    results = [{"error": "API failed"}]
    output = verifier.verify(results)
    assert output["status"] == "partial"
    assert "Errors occurred" in output["summary"]