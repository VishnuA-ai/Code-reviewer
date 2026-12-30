

<div align="center">

# AI Code Reviewer

### Intelligent Code Analysis and Improvement Assistant

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Groq](https://img.shields.io/badge/Groq-AI-000000?style=for-the-badge)](https://groq.com)

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&size=17&pause=1200&color=00D9FF&center=true&vCenter=true&width=650&lines=Write+better+code.;Detect+bugs+and+security+issues.;Understand+and+improve+your+code.)](https://git.io/typing-svg)

**Review. Debug. Improve. Build Better Software.**

</div>

---

## Overview

AI Code Reviewer is an AI-powered code analysis application designed to help developers understand, debug, and improve their source code.

Built using Python, Streamlit, and Groq AI, the application analyzes submitted code and generates structured feedback covering potential bugs, performance improvements, security concerns, and coding best practices.

It also provides corrected code suggestions and test cases to support better software development.

## Features

- **AI-Powered Code Review:** Analyze source code using a large language model.
- **Bug Detection:** Identify potential programming errors.
- **Performance Analysis:** Receive suggestions for improving code efficiency.
- **Security Review:** Highlight potential security concerns.
- **Best Practices:** Get recommendations for cleaner and more maintainable code.
- **Corrected Code:** Generate an improved version of the submitted code.
- **Test Case Suggestions:** Receive test cases for validating code.
- **Multiple Languages:** Select Python, Java, C, C++, JavaScript, SQL, or HTML/CSS.
- **Interactive Interface:** Review code through a Streamlit-based interface.

## Supported Languages

| Language | Support |
|---|---|
| Python | Yes |
| Java | Yes |
| C | Yes |
| C++ | Yes |
| JavaScript | Yes |
| SQL | Yes |
| HTML/CSS | Yes |

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web interface |
| Groq API | AI-powered code analysis |
| Llama 3.3 70B Versatile | Language model |
| python-dotenv | Environment configuration |

## How It Works

1. Select a programming language.
2. Paste your source code into the editor.
3. Click the Review Code button.
4. The application sends the code to the Groq AI model.
5. Receive structured feedback and improvement suggestions.

## AI Review Output

The application generates feedback in the following sections:

- Bugs Found
- Performance Improvements
- Security Concerns
- Best Practices
- Corrected Code
- Test Cases

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/VishnuA-ai/Code-reviewer.git
cd Code-reviewer
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the environment**

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Configure your API key**

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Get an API key from [Groq Console](https://console.groq.com/).

**6. Run the application**

```bash
streamlit run app.py
```

## Project Structure

```text
Code-reviewer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

## Security

- Store API credentials in environment variables.
- Never commit your `.env` file.
- Avoid submitting confidential source code or secrets to external AI services.

## Future Improvements

- GitHub repository integration.
- Automated pull request reviews.
- Support for additional programming languages.
- Code quality scoring.
- Downloadable code review reports.
- Automated testing integration.

## Author

**Vishnu A**

AI & Data Science Student | AI Developer

[GitHub](https://github.com/VishnuA-ai)

---

<div align="center">

**Building smarter tools for better software development.**

⭐ If you find this project useful, consider giving it a star.

</div>

