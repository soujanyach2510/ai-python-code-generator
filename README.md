# Ollama Python Code Generator

An AI-powered Python code generator that converts problem statements into executable Python code using **Ollama Llama 3.1**.

The system automatically runs the generated code, detects runtime errors, and asks the LLM to fix the code until it runs successfully.

This project demonstrates how **LLMs can be used to generate, execute, and iteratively improve code.**

---

# Features

- Generate Python code from natural language prompts
- Execute generated code dynamically
- Detect runtime errors automatically
- Use LLM feedback to fix errors
- Iterative self-correction until code works
- Simple Streamlit interface

---

# How It Works

1. User provides a **problem statement**
2. LLM generates Python code
3. System executes the generated code
4. If an error occurs:
   - Error message is sent back to the LLM
   - LLM generates corrected code
5. Process repeats until code runs successfully

---

# System Architecture

```
User Prompt
     │
     ▼
Streamlit UI
     │
     ▼
Ollama LLM (Llama 3.1)
     │
     ▼
Generated Python Code
     │
     ▼
Python Execution Engine
     │
 ┌───┴───────────────┐
 │                   │
 ▼                   ▼
Error Detected     Success
 │                   │
 ▼                   ▼
Send Error to LLM   Show Output
 │
 ▼
Regenerate Code
```

---

# Project Structure

```
ollama-python-code-generator/
│
├── python_code_generator.py
└── README.md
```

---

# Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Core language |
| Streamlit | User interface |
| Ollama | LLM inference |
| Llama 3.1 | Language model |

---

# Installation

Clone the repository:

```
git clone https://github.com/yourusername/ollama-python-code-generator.git
cd ollama-python-code-generator
```

Install dependencies:

```
pip install streamlit ollama
```

---

# Running the Application

Start Ollama:

```
ollama run llama3.1
```

Run the Streamlit app:

```
streamlit run python_code_generator.py
```

---

# Example Prompt

```
Write a Python program to calculate factorial of a number
```

---

# Example Output

Generated Python code:

```
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)

print(factorial(5))
```

Sample output:

```
120
```

---

# Skills Demonstrated

This project demonstrates:

- LLM-powered code generation
- automated error correction using AI
- dynamic Python code execution
- Streamlit AI application development
- local LLM usage with Ollama

---

# Future Improvements

- support multiple programming languages
- add code explanation feature
- integrate code sandboxing
- add chat-style interface
- support file uploads
