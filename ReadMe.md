
# 🚀 GTM Automation Workflow

This project is a **Go-To-Market (GTM) Automation Workflow** that monitors Reddit posts, classifies their relevance/intent, generates engagement suggestions, and logs results into Google Sheets. It also provides weekly visualization of relevant discussions.

---

## 📌 Features

- **Reddit Tracking**  
  Monitors Reddit posts across communities using specified keywords (e.g., *retention marketing*, *customer churn*, *Shopify growth*).

- **AI-Powered Classification**  
  Uses an LLM to:
  - Determine if a post is **relevant** or **not relevant**.  
  - Classify intent into: `question`, `complaint`, `vendor search`, or `general chatter`.

- **Engagement Prep**  
  - Generates a **1–2 sentence summary** of each relevant post.  
  - Suggests **short, conversational engagement text** (comment/reply/DM).  

- **Data Logging**  
  Saves results into **Google Sheets** with the following columns:
  - Post link  
  - Post summary  
  - Relevance score  
  - Intent  
  - Suggested engagement text  

- **Visualization**  
  - Weekly trends of relevant discussions (line chart for 2025).  

---

## 🛠️ Tech Stack

- **Python 3.9+**
- [PRAW](https://praw.readthedocs.io/) → Reddit API wrapper  
- [LangChain](https://python.langchain.com/) → LLM orchestration  
- [OpenAI API (or local model via LM Studio)](https://platform.openai.com/)  
- [gspread](https://docs.gspread.org/) → Google Sheets API  
- [pandas](https://pandas.pydata.org/) → Data manipulation  
- [matplotlib](https://matplotlib.org/) → Visualization  

---

## 📂 Project Structure

```

.
├── sample.py       # Main script
├── creds.json      # Google service account credentials (not committed to GitHub)
├── README.md       # Project documentation

````

---

## ⚙️ Setup Instructions

### 1. Install Dependencies

```bash
pip install praw pandas langchain gspread google-auth matplotlib
```

### 2. Configure Reddit API

1. Create a Reddit app at: [https://www.reddit.com/prefs/apps](https://www.reddit.com/prefs/apps)
2. Fill in:

   * `client_id`
   * `client_secret`
   * `username`
   * `password`
   * `user_agent`

Update these values inside `sample.py`:

```python
reddit = praw.Reddit(
    client_id="YOUR_CLIENT_ID",
    client_secret="YOUR_CLIENT_SECRET",
    user_agent="gtm-automation-bot/0.1 by u/YOUR_USERNAME",
    username="YOUR_USERNAME",
    password="YOUR_PASSWORD"
)
```

### 3. Configure Google Sheets API

1. Create a Google Cloud project and enable **Google Sheets API**.
2. Create a **Service Account** and download `creds.json`.
3. Share your Google Sheet with the service account email.
4. Update in `sample.py`:

   ```python
   WORKSHEET_NAME = "Sheet1"
   SHEET_ID = "YOUR_SHEET_ID"
   ```

### 4. Configure OpenAI / Local Model

By default, the script uses **LM Studio** (local inference).
You need to use LMStudio in order to run this project.

Environment variables used:

```bash
OPENAI_BASE=http://127.0.0.1:1234/v1
OPENAI_API_KEY=lmstudio
OPENAI_MODEL_ANSWER=gemma-3-4b-it
```

---

## ▶️ Running the Script

```bash
python sample.py
```

The script will:

1. Fetch Reddit posts matching your keywords.
2. Classify & analyze them using LLM.
3. Write structured results to your Google Sheet.
4. Plot a weekly trend chart of relevant discussions.

---

## 📊 Example Output (Google Sheets)

| Post Link                                                    | Post Summary                                                 | Relevance | Intent    | Suggested Engagement                                                                                 |
| ------------------------------------------------------------ | ------------------------------------------------------------ | --------- | --------- | ---------------------------------------------------------------------------------------------------- |
| [https://reddit.com/r/xyz/abc](https://reddit.com/r/xyz/abc) | Author asks about reducing churn in Shopify stores           | relevant  | question  | "That’s a great question! Have you tried using retention emails or loyalty rewards to reduce churn?" |
| [https://reddit.com/r/abc/123](https://reddit.com/r/abc/123) | Complaint about Shopify analytics not showing retention data | relevant  | complaint | "Sorry to hear that! Sometimes third-party tools help with more accurate retention tracking."        |

---

## 📈 Visualization

The script automatically generates a **weekly trend plot** for relevant discussions in 2025:

* **X-axis** → Weeks
* **Y-axis** → Number of relevant posts

This helps visualize spikes in retention-related discussions.

---

## 🔮 Future Improvements

* Add **sentiment analysis** to prioritize positive/negative posts.
* Extend to **LinkedIn API** for broader GTM coverage.
* Add a **feedback loop**: log which engagement suggestions worked and fine-tune scoring.

---

## 👤 Author

**Sounak Saha**

