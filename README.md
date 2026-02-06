# AI Operations Assistant

## Overview

The AI Operations Assistant is an intelligent multi-agent system designed to handle complex user queries by breaking them down into executable tasks. It leverages external APIs to fetch data, such as GitHub repository searches and weather information, while incorporating advanced features like dynamic query parsing, caching, parallel execution, and cost tracking. The system is built with a modular agent-based architecture, making it scalable and maintainable.

This project demonstrates expertise in AI agent design, API integration, asynchronous programming, and full-stack development with a focus on reliability, performance, and user experience.

## Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Testing](#testing)
- [Contributing](#contributing)
- [License](#license)

## Features

- **Multi-Agent Architecture**: Separate agents for planning, execution, and verification.
- **Dynamic Query Parsing**: Automatically extracts parameters like cities, programming languages, topics, limits, and units from natural language input.
- **API Integration**: Supports GitHub API for repository searches and OpenWeatherMap API for weather data.
- **Caching**: In-memory caching to reduce API calls and improve performance.
- **Parallel Execution**: Asynchronous task execution for faster response times.
- **Cost Tracking**: Monitors API usage and estimates costs.
- **Error Handling**: Robust error handling with fallbacks and logging.
- **Web UI**: Interactive Streamlit-based interface with data tables and session history.
- **Console Interface**: Command-line interface for quick testing.
- **Comprehensive Testing**: Unit tests covering all major components.
- **Modular Design**: Easily extensible with new tools and agents.

## Architecture

The system follows an agent-based architecture inspired by AI orchestration patterns:

```
User Input
    ↓
Planner Agent
    ↓
Execution Plan (JSON)
    ↓
Executor Agent
    ↓ (Parallel API Calls)
Tools (GitHub, Weather)
    ↓
Raw Results
    ↓
Verifier Agent
    ↓
Summarized Output
    ↓
UI/Console Display
```

### Components

- **Planner Agent** (`agents/planner.py`): Analyzes user input using regex and keyword matching to extract entities (e.g., cities, languages, topics). Creates a structured JSON plan with actions and parameters.

- **Executor Agent** (`agents/executor.py`): Executes the plan asynchronously, calling appropriate tools. Tracks API calls and costs. Handles errors gracefully.

- **Verifier Agent** (`agents/verifier.py`): Processes execution results, using an LLM (or fallback) to generate human-readable summaries.

- **Tools** (`tools/`): Modular wrappers for external APIs.
  - `github_tool.py`: Searches GitHub repositories with flexible queries (languages, topics).
  - `weather_tool.py`: Fetches current weather data with unit conversion.

- **UI** (`app.py`): Streamlit web application displaying plans, results in tables, and maintaining session history.

- **Constants** (`constants.py`): Centralized configuration for defaults and mappings.

### Data Flow

1. User submits a query (e.g., "Top 5 machine learning repos on GitHub").
2. Planner parses the query: detects "machine learning" as topic, "5" as limit.
3. Executor calls GitHub tool with query="machine learning", limit=5.
4. Tool fetches data, applies caching if available.
5. Verifier summarizes the results.
6. Output is displayed in console or UI.

## How It Works

The assistant operates in three phases:

### Planning Phase
- Uses rule-based parsing to identify intent and parameters.
- Supports complex queries by combining multiple actions (though currently focused on single actions).
- Defaults to safe fallbacks (e.g., London weather if no city specified).

### Execution Phase
- Asynchronous execution using `asyncio` for non-blocking API calls.
- Parallel processing of multiple steps if present.
- Cost calculation based on API call counts.

### Verification Phase
- LLM-powered summarization for natural language output.
- Fallback to simple text summaries if LLM fails.

The system is designed for extensibility: new tools can be added by implementing a simple interface, and new agents can be introduced for specialized tasks.

## Project Structure

```
ai_ops_assistant/
├── main.py                 # Console entry point
├── app.py                  # Streamlit web UI
├── requirements.txt        # Python dependencies
├── constants.py            # Configuration constants
├── README.md               # This file
├── .env.example            # API key template
├── agents/
│   ├── planner.py          # Planning agent
│   ├── executor.py         # Execution agent
│   └── verifier.py         # Verification agent
├── tools/
│   ├── github_tool.py      # GitHub API tool
│   └── weather_tool.py     # Weather API tool
├── llm/
│   └── hf_client.py         # Hugging Face LLM client (with mock fallback)
└── tests/
    ├── test_planner.py     # Planner tests
    ├── test_executor.py    # Executor tests
    └── test_verifier.py    # Verifier tests
```

## Technologies Used

- **Language**: Python 3.10+
- **Web Framework**: Streamlit for UI
- **Async Programming**: asyncio for parallel execution
- **APIs**: GitHub REST API, OpenWeatherMap API
- **LLM**: Hugging Face Transformers (with mock data fallback)
- **Testing**: pytest
- **Caching**: In-memory dictionaries
- **Logging**: Python logging module
- **Environment Management**: python-dotenv for API keys

## Prerequisites

- Python 3.10 or higher
- Git (for cloning)
- API keys for external services (optional for basic functionality with fallbacks)

## Installation

1. **Clone the Repository**:
   ```bash
   git clone <repository-url>
   cd ai_ops_assistant
   ```

2. **Create Virtual Environment** (recommended):
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set Up Environment Variables**:
   - Copy `.env.example` to `.env`
   - Add your API keys (see Configuration section)

## Configuration

### API Keys
Create a `.env` file in the root directory:

```env
OPENWEATHER_API_KEY=your_openweather_api_key_here
GITHUB_TOKEN=your_github_token_here
HUGGINGFACE_API_TOKEN=your_huggingface_api_token_here
```

- **OpenWeatherMap**: Sign up at [openweathermap.org](https://openweathermap.org/api) for a free API key.
- **GitHub**: Create a personal access token at [github.com/settings/tokens](https://github.com/settings/tokens) (optional, but recommended for higher rate limits).
- **Hugging Face**: Get an API token from [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) (optional, system falls back to mock summaries).

If API keys are missing, the system uses mock data or public endpoints where possible.

### Constants
Modify `constants.py` to adjust defaults:
- `DEFAULT_UNITS`: "metric" or "imperial"
- `DEFAULT_LANGUAGE`: Default programming language for GitHub searches
- `DEFAULT_LIMIT`: Default number of results
- `SUPPORTED_LANGUAGES`: List of supported languages

## Usage

### Console Interface
Run the assistant from command line:

```bash
python main.py "Your query here"
```

Examples:
- `python main.py "Weather in Tokyo"`
- `python main.py "Top 10 Python repositories on GitHub"`
- `python main.py "Show me machine learning repos"`

### Web Interface
Launch the interactive web app:

```bash
streamlit run app.py
```

- Enter queries in the text input.
- View execution plans and results in formatted tables.
- Session history is maintained across interactions.

### Example Queries

1. **Weather Query**:
   - Input: "What's the weather like in Paris in Fahrenheit?"
   - Output: Current weather data in imperial units.

2. **GitHub Query**:
   - Input: "List top 5 JavaScript repositories"
   - Output: Top 5 JS repos with stars, URLs, and descriptions.

3. **Complex Query**:
   - Input: "What's the weather in Delhi and get the top 5 python repos"
   - Output: Gives output of both weather and repos.

The system dynamically parses queries to extract parameters, ensuring flexible and intuitive interactions.

## Testing

Run the test suite to verify functionality:

```bash
python -m pytest tests/ -v
```

Tests cover:
- Query parsing and plan creation
- API tool execution
- Result verification
- Error handling scenarios

All tests should pass before deployment.

## Contributing

1. Fork the repository.
2. Create a feature branch.
3. Add tests for new functionality.
4. Ensure all tests pass.
5. Submit a pull request.

When adding new tools:
- Implement the tool in `tools/`
- Update the executor to handle new actions
- Add corresponding tests

