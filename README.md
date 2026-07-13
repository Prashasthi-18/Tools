# TOOLS

A collection of practical examples demonstrating Tool Calling and Agent Development using LangChain and modern Large Language Models (LLMs).

This project explores how LLMs can interact with external tools, execute functions, and build intelligent AI agents capable of solving real-world tasks.

---

## Features

* Tool Calling with LangChain
* Custom Tool Creation
* Tool Binding
* Multiple Tool Calling Examples
* AI Agent Development
* News Summarization Agent
* Chat History Management
* Function Wrapping for Tools
* Modular and Beginner-Friendly Code

---

## Project Structure

```text
TOOLS-Part 3/
│── agents.py
│── custom_Tool.py
│── history.py
│── news_summarizer.py
│── requirements.txt
│── tool_binding.py
│── tool_binding2.py
│── tool_calling.py
│── wrap_tool_call.py
│── create_agent/
└── README.md
```

---

## Tech Stack

* Python
* LangChain
* OpenAI / Compatible LLMs
* Python Tool Calling
* Environment Variables (`.env`)

---

## Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/TOOLS-Part-3.git
```

Navigate to the project directory:

```bash
cd TOOLS-Part-3
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment.

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root and add your API keys.

Example:

```env
OPENAI_API_KEY=your_api_key
```

Add any additional API keys required by the project.

---

## Running the Project

Run any example file using:

```bash
python filename.py
```

Example:

```bash
python tool_calling.py
```

or

```bash
python news_summarizer.py
```

---

## Learning Objectives

This project demonstrates:

* Building AI agents using LangChain
* Tool Calling with LLMs
* Creating Custom Tools
* Binding Multiple Tools
* Managing Conversation History
* Designing Modular AI Applications
* Integrating External Functions with LLMs

---

## Contributing

Contributions, suggestions, and improvements are welcome. Feel free to fork the repository, create a new branch, and submit a pull request.

---

## License

This project is intended for educational and learning purposes.
