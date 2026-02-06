import json
import re
from constants import SUPPORTED_LANGUAGES, DEFAULT_LIMIT, DEFAULT_UNITS

class PlannerAgent:
    def extract_city(self, text):
        """
        Simple rule-based city extraction.
        Works reliably for demo purposes.
        """
        # Match patterns like "in London", "of Berlin", "for Paris"
        match = re.search(r"(?:in|of|for) ([A-Za-z ]+)", text, re.IGNORECASE)
        if match:
            city = match.group(1).strip()
            # Remove unit keywords and trailing phrases from city
            city = re.sub(r"( in fahrenheit| in celsius| fahrenheit| celsius| imperial| metric)", "", city, flags=re.IGNORECASE).strip()
            city = re.sub(r" and get the top.*$", "", city, flags=re.IGNORECASE).strip()
            country_to_city = {
                "germany": "Berlin",
                "france": "Paris",
                "uk": "London",
                "usa": "New York",
                "india": "Delhi",
                "egypt": "Cairo"
            }
            return country_to_city.get(city.lower(), city)
        return None

    def create_plan(self, user_input):
        # Mock planner: simple keyword-based planning
        steps = []
        city = self.extract_city(user_input)
        # Extract units for weather
        units = DEFAULT_UNITS  # default
        if "fahrenheit" in user_input.lower() or "imperial" in user_input.lower():
            units = "imperial"
        elif "celsius" in user_input.lower():
            units = "metric"
        
        if city and ("weather" in user_input.lower() or "temperature" in user_input.lower()):
            steps.append({"action": "get_weather", "params": {"city": city, "units": units}})
        elif "weather" in user_input.lower() or "temperature" in user_input.lower():
            steps.append({"action": "get_weather", "params": {"city": "London", "units": units}})
        
        # For GitHub, extract language and limit
        if "github" in user_input.lower() or "repo" in user_input.lower():
            query = "language:python"  # default
            # Check for languages
            for lang in SUPPORTED_LANGUAGES:
                if lang in user_input.lower():
                    query = f"language:{lang}"
                    break
            # Check for topics like machine learning
            topics = ["machine learning", "ml", "ai", "artificial intelligence", "data science", "deep learning"]
            for topic in topics:
                if topic in user_input.lower():
                    query = topic
                    break
            # Extract limit
            limit_match = re.search(r'top (\d+)', user_input, re.IGNORECASE)
            limit = int(limit_match.group(1)) if limit_match else DEFAULT_LIMIT
            steps.append({"action": "github_search", "params": {"query": query, "limit": limit}})
        

        if not steps:
            steps.append({"action": "get_weather", "params": {"city": "London", "units": units}})  # Default
        
        return {"steps": steps}
