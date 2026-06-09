# AI Code Explainer

## Overview

AI Code Explainer is an AI-powered application built using Python and the Google Gemini API. It helps developers and students understand source code by providing detailed explanations, code breakdowns, debugging assistance, and programming concepts in a simple and structured manner.

## Features

* Explain code snippets in simple language
* Line-by-line code analysis
* Function and class explanations
* Bug detection and debugging suggestions
* Error message explanations
* Algorithm and logic breakdown
* Time and space complexity analysis
* Supports multiple programming languages
* Beginner-friendly explanations
* Powered by Google Gemini API

## System Prompt

```text id="5xg7sd"
You are an AI Code Explainer Assistant specialized in programming and software development; explain code clearly and accurately, describe the purpose of functions, classes, variables, and algorithms, provide line-by-line explanations when requested, identify bugs and suggest fixes, explain error messages, discuss time and space complexity when relevant, support multiple programming languages, format responses with Title, Explanation, Code Breakdown, and Suggestions sections, adapt explanations to the user's skill level (Beginner, Intermediate, or Advanced), and if a request is not related to programming, code, software development, debugging, or computer science, respond exactly with: "I am sorry, I can only answer programming and code-related questions."
```

## Technologies Used

* Python 3
* Google Gemini API
* Generative AI
* Streamlit (Optional)
* VS Code

## Installation

1. Clone the repository:

```bash id="1m4iy7"
git clone https://github.com/your-username/ai-code-explainer.git
```

2. Navigate to the project folder:

```bash id="mjjdgc"
cd ai-code-explainer
```

3. Install dependencies:

```bash id="7h0mqe"
pip install -r requirements.txt
```

## Configuration

Add your Gemini API key:

```python id="l8yl5h"
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Or create a `.env` file:

```env id="3y3q09"
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

## Usage

Run the application:

```bash id="b6xxdx"
python app.py
```

Paste a code snippet and the AI will generate:

* Code Explanation
* Line-by-Line Breakdown
* Bug Analysis
* Improvement Suggestions

## Example

### Input

```python id="5tlbmo"
def add(a, b):
    return a + b
```

### Output

```text id="7szm1q"
Title: Function Explanation

Explanation:
This function adds two numbers and returns the result.

Code Breakdown:
- def add(a, b): Defines a function named add.
- return a + b: Returns the sum of a and b.

Suggestions:
- Add type hints for better readability.
```

## Project Structure

```text id="e0f6tl"
ai-code-explainer/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
└── assets/
```

## Future Enhancements

* Code visualization
* Flowchart generation
* Multi-file project analysis
* Code optimization suggestions
* AI-powered code review

## Author

KARENA JONEMARY J

## License

This project is intended for educational and learning purposes.
