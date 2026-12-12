# 📝 SummarizeAI — AI Text Summarizer

SummarizeAI is an AI-powered text summarization application built using Python, LangChain, Ollama and Streamlit. It transforms lengthy articles, study notes and reports into concise and meaningful summaries based on user preferences.

The application uses a locally running Llama 3.2 language model, eliminating the need for paid API services.

## 🚀 Features

- AI-powered text summarization
- Customizable summary length — Short, Medium and Detailed
- Paragraph and bullet-point output formats
- Multilingual output selection — English, Hindi and Gujarati
- Local LLM integration using Ollama
- Interactive and user-friendly Streamlit interface
- Download generated summaries as TXT files
- Input validation and error handling
- Session state management

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| LangChain | LLM orchestration |
| Ollama | Local LLM inference |
| Llama 3.2 1B | Language model |
| Streamlit | User interface |
| LCEL | Chain construction |

## 🧠 LangChain Concepts Used

- ChatOllama
- PromptTemplate
- StrOutputParser
- LangChain Expression Language (LCEL)
- RunnableSequence
- Dynamic prompt variables
- Chain invocation

## ⚙️ Project Architecture

```text
User Input (Streamlit)
        ↓
Input Validation
        ↓
PromptTemplate
        ↓
ChatOllama (Llama 3.2)
        ↓
StrOutputParser
        ↓
Generated Summary
        ↓
Display and Download
```

## 📂 Project Structure

```text
SummarizeAI/
│
├── app.py
├── summarizer.py
├── requirements.txt
├── .gitignore
└── README.md
```

- `app.py` — Streamlit user interface
- `summarizer.py` — LangChain model, prompt and summarization chain
- `requirements.txt` — Project dependencies
- `.gitignore` — Excludes unnecessary files
- `README.md` — Project documentation

## 💻 Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd SummarizeAI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download and install Ollama from:

https://ollama.com/download

### 5. Download the language model

```bash
ollama pull llama3.2:1b
```

Make sure Ollama is running before starting the application.

### 6. Run the Streamlit application

```bash
streamlit run app.py
```

## 📖 How to Use

1. Launch the Streamlit application.
2. Enter or paste the text you want to summarize.
3. Select the desired summary length.
4. Choose paragraph or bullet-point format.
5. Select the output language.
6. Click Generate Summary.
7. View or download the generated summary.

## 🎯 Learning Objectives

This project was developed to gain practical experience in:

- Integrating local language models with LangChain.
- Creating dynamic prompt templates.
- Building LLM pipelines using LCEL.
- Processing model responses using output parsers.
- Integrating LangChain with Streamlit.
- Developing end-to-end generative AI applications.

## ⚠️ Limitations

- Ollama must be installed and running locally.
- Summary quality depends on the selected language model.
- Smaller models may struggle with lengthy text and multilingual summarization.
- Generated summaries may require factual verification.

## 🔮 Future Enhancements

- PDF document summarization
- Website content summarization
- Keyword extraction
- Word count and text reduction analytics
- Long-document summarization using text splitters
- Summary history
- Multiple language model support

## 👨‍💻 Author

**Zenic Tandel**

Developed as part of my Generative AI and LangChain learning journey.