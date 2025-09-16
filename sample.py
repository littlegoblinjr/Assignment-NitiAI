import praw
import pandas as pd
import re
import langchain
from langchain_openai import ChatOpenAI
import os
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import gspread
from google.oauth2.service_account import Credentials
import matplotlib.pyplot as plt




scopes = ["https://www.googleapis.com/auth/spreadsheets"]
creds = Credentials.from_service_account_file("creds.json", scopes=scopes)
client = gspread.authorize(creds)
WORKSHEET_NAME = "Sheet1"
SHEET_ID = "1zx9if1dZ2zfXF6ekQDyFYHHh1bU2ewUb_WAl9VjpJpw"
workbook = client.open_by_key(SHEET_ID)


OPENAI_BASE = os.getenv("OPENAI_BASE", "http://127.0.0.1:1234/v1")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "lmstudio")
OPENAI_MODEL_ANSWER = os.getenv("OPENAI_MODEL_ANSWER", "gemma-3-4b-it")


llm_answer = ChatOpenAI(model = OPENAI_MODEL_ANSWER, base_url = OPENAI_BASE, temperature = 0, api_key = OPENAI_API_KEY)

pattern = re.compile(
    r"(retention(\s*|\-*)marketing)|"      # retention marketing, retention-marketing
    r"(customer(\s*|\-*)retention)|"      # customer retention
    r"(shopify(\s*|\-*)growth)|"          # shopify growth, shopify-growth
    r"(shopify(\s*|\-*)store)|"           # shopify store
    r"(churn)|"                            # churn
    r"(customer(\s*|\-*)churn)|"          # customer churn
    r"(reduce(\s*|\-*)churn)",            # reduce churn
    re.IGNORECASE
)

reddit = praw.Reddit(
    client_id="5rZ9LRnsqo62onTLM7IQpA",
    client_secret="tIol9CXWOKN2uh1L8ZcS7-A9HfoT4w",
    user_agent="gtm-automation-bot/0.1 by u/Tiny_Advance4617",
    username="Tiny_Advance4617",
    password="Sounak123@"   # must be real Reddit password, not Google login
)


#author, link, content, timestamp, community/group

data = []

subreddit = reddit.subreddit("all")
query = '"retention marketing" OR "customer retention" OR "retention-marketing" OR \
"shopify growth" OR "shopify store" OR churn OR "customer churn" OR "reduce churn"'   
for post in subreddit.search(query, limit=40):
    
    text = post.title + " " + post.selftext
    
    if pattern.search(text):
        
        data.append({
                
                "author": str(post.author),
                "link": f"https://reddit.com{post.permalink}",
                "content": f"{post.selftext}",
                "title": f"{post.title}",
                "timestamp":f"{post.created_utc}",
                "community":f"{post.subreddit.display_name}"
        })
        

df = pd.DataFrame(data)


summary_prompt = ChatPromptTemplate.from_template(
    """
You are a concise summarizer.

Task:
Given a Reddit post, generate a short 1–2 sentence summary of the content.

Rules:
- Only output the summary.
- Do not include engagement suggestions, explanations, or any extra text.

Post:
{post_text}
"""
)

engagement_prompt = ChatPromptTemplate.from_template(
    """
You are a social media engagement assistant.

Task:
Given a Reddit post, generate a short engagement suggestion (either a comment/reply or a DM draft) tailored to the post.

Requirements:
- Keep it conversational and natural.
- Show empathy or curiosity based on the post.
- Do not summarize the post.
- Only output the suggested engagement text (no explanations).

Post:
{post_text}
"""
)


intent_prompt = ChatPromptTemplate.from_template(
    """
You are an intent classifier for Reddit posts.

Task:
Classify the intent of the post into one of these categories:

1. question → The author is asking for advice, information, or help.  
2. complaint → The author is expressing frustration, dissatisfaction, or a problem.  
3. vendor search → The author is looking for tools, services, or vendors.  
4. general chatter → The author is sharing updates, thoughts, or casual discussion not seeking action.  

Rules:
- Reply with only one of: "question", "complaint", "vendor search", or "general chatter".
- Do not add explanations.

Post:
{post_text}
"""
)

classifier_prompt = ChatPromptTemplate.from_template(
    
    """
You are a strict classifier.

Task:
Given a Reddit post, decide if it is relevant or not relevant.

Context:
Relevant posts are those that discuss retention marketing, customer retention, Shopify growth, Shopify stores, or customer churn.
Irrelevant posts are those that do not discuss these topics.

Rules:
- Reply with only one word: "relevant" or "not relevant".
- Do not add explanations.

Post:
{post_text}
"""
)

classifier_results = []
intent_results = []
summary_results = []
engagement_results = []

for _, row in df.iterrows():
    
    post_text = row['title'] + " " + row["content"]
    
    classifier_chain = classifier_prompt | llm_answer | StrOutputParser()
    
    intent_chain = intent_prompt | llm_answer | StrOutputParser()
    
    summary_chain = summary_prompt | llm_answer | StrOutputParser()
    
    engagement_chain = engagement_prompt | llm_answer | StrOutputParser()  
    
    classifier_response = classifier_chain.invoke({"post_text": post_text})
    
    intent_response = intent_chain.invoke({"post_text": post_text})
    
    summary_response = summary_chain.invoke({"post_text": post_text})
    
    engagement_response = engagement_chain.invoke({"post_text": post_text})
    
    intent_results.append(intent_response)
    classifier_results.append(classifier_response)
    summary_results.append(summary_response)
    engagement_results.append(engagement_response)
    
df['relevance'] = classifier_results
df['intent'] = intent_results
df['post_summary'] = summary_results
df['suggested_engagement_text'] = engagement_results

worksheet = workbook.worksheet(WORKSHEET_NAME)

# Clear old data
worksheet.clear()

selected_df = df[["link", "post_summary", "relevance", "intent", "suggested_engagement_text"]]
# Prepare header + rows from DataFrame
rows = [selected_df.columns.values.tolist()] + selected_df.values.tolist()

# Write data to Google Sheet
worksheet.update(rows)


df['timestamp'] = pd.to_datetime(df['timestamp'], unit='s')

# Filter relevant posts
relevant_df = df[df['relevance'] == "relevant"]

# Filter for year 2025 only
relevant_df = relevant_df[relevant_df['timestamp'].dt.year == 2025]

# Resample weekly
weekly_trends = relevant_df.resample('W', on='timestamp').size()

# Plot
plt.figure(figsize=(10,5))
plt.plot(weekly_trends.index, weekly_trends.values, marker='o')
plt.title("Weekly Trends of Relevant Discussions (2025)")
plt.xlabel("Week")
plt.ylabel("Number of Relevant Posts")
plt.grid(True)
plt.show()
    
    
    
    
    
    
    

        
        
        
    