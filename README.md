# 🤖 Smart Chatbot – Groq AI + Live Search + Website Reader

An AI-powered chatbot built using Python, Groq API, and Gradio that can answer questions, search the web for recent information, and read and summarize website content.

## 📌 Overview

The Smart Chatbot combines a language model with web search and website content extraction to provide a more informative conversational experience.

Users can interact with the chatbot through a simple web interface, ask general questions, request recent information, or provide a website URL to retrieve and summarize its content.

## ✨ Features

- **AI-Powered Conversations:** Generates responses to user questions using a Groq-hosted language model.
- **Live Web Search:** Retrieves web search results for queries containing keywords such as latest, today, news, and current price.
- **Website Reader:** Extracts readable text from user-provided website URLs using BeautifulSoup.
- **Website Summarization:** Processes extracted website content and generates AI-powered summaries.
- **Conversation History:** Maintains conversation context during the chatbot session.
- **Interactive Interface:** Provides an easy-to-use chatbot interface built with Gradio.
- **Secure API Integration:** Retrieves the Groq API key through Google Colab Secrets.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq API | AI model integration |
| GPT-OSS-20B | Language model used for generating responses |
| Gradio | Interactive chatbot interface |
| Requests | Fetching website content |
| BeautifulSoup | HTML parsing and text extraction |
| DDGS | Web search functionality |
| Google Colab | Development and execution environment |

## ⚙️ How It Works

1. The user enters a question, search query, or website URL.
2. The chatbot checks the input to identify the type of request.
3. If a website URL is provided, Requests fetches the webpage and BeautifulSoup extracts its readable text.
4. If the query contains supported recent-information keywords, DDGS retrieves web search results.
5. The extracted website content or search results are added to the user's message.
6. The Groq API sends the conversation to the GPT-OSS-20B model.
7. The generated response is displayed through the Gradio interface.

## 📂 Project Structure

```text
smart-chatbot/
│
├── smart_chatbot.ipynb    # Main chatbot implementation
├── requirements.txt       # Required Python libraries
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

- Generate an API key from the Groq Console.
- Open your Google Colab notebook.
- Navigate to Secrets.
- Add a secret named `SMARTCHATBOT`.
- Paste your Groq API key as its value.
- Enable notebook access.

The notebook retrieves the key securely:

```python
from google.colab import userdata
from groq import Groq

client = Groq(
    api_key=userdata.get("SMARTCHATBOT")
)
```

**Important:** Never upload your actual API key to GitHub.

### 5. Run the Project

- Open `smart_chatbot.ipynb` in Google Colab.
- Execute the notebook cells in order.
- Launch the Gradio interface.
- Start interacting with the chatbot.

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
What are the latest AI news today?
```

## 🔮 Future Enhancements

- Improve search result relevance and source presentation.
- Add PDF and document reading capabilities.
- Implement improved conversation memory.
- Add support for more types of user queries.
- Deploy the application on a permanent hosting platform.

## 👨‍💻 Author

**Amogh Pawar**

GitHub: [@amoghpawar](https://github.com/amoghpawar)

---

⭐ If you find this project useful, consider giving the repository a star!
