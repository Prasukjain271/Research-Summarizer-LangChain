# 🔍 AI Research Summarizer
### A Mentor-Guided LangChain & Google Gemini Project

This repository contains a **Streamlit** application that acts as a research assistant. It uses **LangChain** to interface with **Google Gemini** models, allowing users to generate tailored summaries of complex technical topics.

---

## 🎓 Project Overview
As a student of AI orchestration, I built this tool to explore two primary ways of interacting with Large Language Models (LLMs):

1.  **LCEL (LangChain Expression Language):** Using the pipe operator (`|`) to create a seamless data flow from Prompt → Model.
2.  **Manual Invocation:** Manually formatting a `ChatPromptTemplate` before passing it to the model.



---

## 🛠️ Features
* **Dynamic Prompting:** Summaries change based on User Input (Topic), Complexity (Style), and Depth (Length).
* **Multi-Model Support:** Demonstrates implementation for both `gemini-1.5-flash` and `gemini-2.0-flash`.

---

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have Python 3.9+ installed. You will also need a Google AI Studio API Key.

### 2. Installation
Clone the repository and install the required packages:
```bash
git clone [https://github.com/Prasukjain271/Research-Summarizer-LangChain.git](https://github.com/Prasukjain271/Research-Summarizer-LangChain.git)
cd Research-Summarizer-LangChain
pip install langchain-google-genai streamlit python-dotenv
