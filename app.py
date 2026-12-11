import os
import gradio as gr
import requests
from bs4 import BeautifulSoup
from groq import Groq
from ddgs import DDGS
from urllib.parse import urljoin

# Connect to Groq using Render environment variable
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY environment variable is missing.")

client = Groq(api_key=api_key)

chat_history = []

# Read website content
def search_web(query):
    try:
        results = []

        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=5):
                title = r.get("title", "No title")
                url = r.get("href", "")
                snippet = r.get("body", "No description available.")

                # Convert relative URLs to complete URLs
                if url.startswith("/"):
                    url = urljoin("https://duckduckgo.com", url)

                results.append(
                    f"Title: {title}\n"
                    f"URL: {url}\n"
                    f"Description: {snippet}"
                )

        return "\n\n".join(results) if results else "No live results found."

    except Exception as e:
        return f"Search error: {e}"



# Search the web


def search_web(query):
    try:
        results = []
        with DDGS() as ddgs:
            for r in ddgs.text(
                query,
                max_results=5,
                backend="auto"
            ):
                title = r.get("title", "No title")
                url = r.get("href", "")
                snippet = r.get("body", "No description available.")

                results.append(
                    f"Title: {title}\n"
                    f"URL: {url}\n"
                    f"Description: {snippet}"
                )

        return "\n\n".join(results) if results else "No live results found."

    except Exception as e:
        return f"Search error: {e}"




# Main chatbot function
def chat_with_ai(user_input):
    global chat_history

    if not user_input.strip():
        return "Please type something!"

   
    if not chat_history:
        chat_history.append({
            "role": "system",
            "content": """
        You are a helpful AI assistant.

        Instructions:
        1. Answer questions clearly and accurately.
        2. When live search results are provided, prioritize those results over your older knowledge.
        3. Use the supplied information to summarize recent developments.
        4. Include source URLs when available.
        5. Never invent facts, dates, or source links.
        6. If search results are unavailable, clearly inform the user.
        7. If website content is provided, answer using that content.
        8. Distinguish verified information from uncertainty.
        """
        })


    if "http" in user_input:
        for word in user_input.split():
            if word.startswith("http"):
                site_data = fetch_website_info(word)
                user_input += f"\n\n[Website Data: {site_data}]"

    
    elif any(keyword in user_input.lower() for keyword in [
        "latest", "recent", "today", "now", "current",
        "current price", "news", "developments",
        "trends", "trending", "breaking",
        "announcement", "announcements",
        "release", "releases", "this week",
        "this month", "2026"
    ]):
        search_results = search_web(user_input)
        user_input += f"\n\n[Live Search Results:\n{search_results}]"

    chat_history.append({
        "role": "user",
        "content": user_input
    })

    try:
        resp = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=chat_history,
            max_tokens=500,
            temperature=0.7
        )

        assistant_msg = resp.choices[0].message.content

    except Exception as e:
        return f"Error: {e}"

    chat_history.append({
        "role": "assistant",
        "content": assistant_msg
    })

    return assistant_msg


# Gradio interface
demo = gr.Interface(
    fn=chat_with_ai,
    inputs=gr.Textbox(
        lines=2,
        placeholder="Ask anything or paste a website URL",
        label="Your Prompt"
    ),
    outputs=gr.Markdown(),
    title="Smart Chatbot (Groq AI + Live Search + Website Reader)",
    description="Chat with an AI assistant that can search the web and read websites."
)

# Start application on Render
demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 10000))
)
