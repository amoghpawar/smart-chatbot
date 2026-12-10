# 🤖 Smart Chatbot – Groq AI + Live Search + Website Reader

An AI-powered chatbot built using Python, Groq API, and Gradio. It supports conversational interactions, web search for recent information, and website content extraction and summarization.

## 📌 Overview

The Smart Chatbot combines a language model with web search and website content extraction to provide an interactive conversational experience.

Users can ask general questions, search for recent information, or provide website URLs to retrieve and summarize readable webpage content.

## ✨ Features

- **AI-Powered Conversations:** Generates responses using a Groq-hosted language model.
- **Live Web Search:** Retrieves web search results for queries containing supported keywords such as latest, today, news, and current price.
- **Website Reader:** Fetches webpage content using Requests and extracts readable text using BeautifulSoup.
- **Website Summarization:** Uses AI to summarize extracted website content.
- **Conversation History:** Maintains conversational context during the application session.
- **Interactive Interface:** Provides a simple chatbot interface using Gradio.
- **Secure API Integration:** Uses environment variables to protect the Groq API key.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq API | AI model integration |
| GPT-OSS-20B | Language model |
| Gradio | Interactive chatbot interface |
| Requests | Fetching webpage content |
| BeautifulSoup | HTML parsing and text extraction |
| DDGS | Web search functionality |
| Google Colab | Notebook-based development |

## ⚙️ How It Works

1. The user enters a question, search query, or website URL.
2. The chatbot identifies the type of input.
3. For website URLs, Requests fetches webpage content and BeautifulSoup extracts readable text.
4. For queries containing supported search keywords, DDGS retrieves web search results.
5. The retrieved content is added to the conversation.
6. The Groq API processes the conversation using GPT-OSS-20B.
7. The generated response is displayed through the Gradio interface.

## 📂 Project Structure

```text
smart-chatbot/
│
├── app.py                 # Main application for Render deployment
├── smart_chatbot.ipynb    # Notebook-based implementation
├── requirements.txt       # Project dependencies
├── README.md              # Project documentation
└── .gitignore             # Files excluded from Git tracking
```

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/amoghpawar/smart-chatbot.git
```

### 2. Navigate to the Project Directory

```bash
cd smart-chatbot
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API Key

Generate an API key from the Groq Console.

For local execution, configure an environment variable:

```text
GROQ_API_KEY=your_groq_api_key
```

For Google Colab, store the key in Colab Secrets and retrieve it securely.

For Render deployment:

1. Open your Render dashboard.
2. Select the Smart Chatbot service.
3. Navigate to Environment Variables.
4. Add `GROQ_API_KEY` as the key and your API key as its value.

**Important:** Never upload your actual API key to GitHub or share it publicly.

### 5. Run the Application

For the deployed application, visit the live link below.

For local execution:

```bash
python app.py
```

For notebook execution, open `smart_chatbot.ipynb` in Google Colab and execute the cells in order.

## 🌐 Live Demo

**Try the deployed application:**

https://smart-chatbot-trpa.onrender.com

*Note: The free hosting service may take some time to start after a period of inactivity.*

## 💬 Example Use Cases

**General Conversation**

```text
Hello, introduce yourself.
```

**Website Reading**

```text
Summarize https://www.python.org
```

**Live Web Search**

```text
What are the latest AI developments today?
```

## 🔮 Future Enhancements

- Improve search result relevance and source presentation.
- Add PDF and document reading capabilities.
- Implement improved conversation memory.
- Support more types of user queries.
- Enhance source verification and response accuracy.

## 👨‍💻 Author

**Amogh Pawar**

GitHub: https://github.com/amoghpawar

---

⭐ If you find this project useful, consider giving the repository a star!
