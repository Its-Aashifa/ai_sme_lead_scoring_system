\# AI-Powered Lead Scoring \& Outreach System



A production-structured AI pipeline that scores and ranks business leads by conversion likelihood and generates personalised outreach messages using LLaMA3 via Groq.



Built as part of preparation for an AI Research Intern role — focused on clean modular architecture, real LLM integration, and production-ready practices.



---



\## What It Does



\- Loads and preprocesses lead data from CSV

\- Scores each lead 0–100 based on real conversion signals

\- Ranks leads from highest to lowest conversion likelihood

\- Generates personalised B2B outreach emails for top leads using LLaMA3



---



\## Project Structure



```

ai\_sme\_lead\_scoring\_system/

├── data/

│   └── leads.csv          # Lead dataset with 15 records

├── config.py              # Loads environment variables

├── ingestion.py           # Data loading and preprocessing

├── scorer.py              # Lead scoring and ranking logic

├── outreach.py            # LLM-powered outreach generation

├── main.py                # Pipeline orchestrator

├── .env                   # API keys and config (not shared)

└── requirements.txt       # Dependencies

```



Each module has one responsibility — changing one part doesn't break the others.



---



\## Lead Scoring Logic



Scores are calculated out of 100 based on:



| Signal | Weight | Reasoning |

|---|---|---|

| Engagement Score | 40 pts | Strongest predictor of interest |

| Lead Source | 20 pts | Referral > Website > Social > Ads |

| Decision Maker | 15 pts | Can they actually buy |

| Budget Range | 15 pts | High / Medium / Low |

| Days Since Contact | 10 pts | Recency — colder leads score lower |



---



\## Tech Stack



\- \*\*Python\*\* — core language

\- \*\*Pandas\*\* — data loading and processing

\- \*\*Groq (LLaMA3)\*\* — outreach message generation

\- \*\*python-dotenv\*\* — environment variable management

\- \*\*OOP\*\* — modular class-based architecture

\- \*\*Logging\*\* — production-ready logging throughout



---



\## Sample Output



```

--- LEAD SCORING RESULTS ---

&nbsp;  company\_name  lead\_score    source  converted

0      TechCorp         100  Referral          1

2    FinanceHub         100  Referral          1

5  EnterpriseLtd        100  Referral          1

1    RetailPlus          83   Website          1

9     CloudBase          68   Website          1

3      SmallBiz          20       Ads          0



--- PERSONALISED OUTREACH MESSAGES ---



Company: TechCorp (Score: 100)

----------------------------------------

Subject: Scale TechCorp with XYZ



Hi TechCorp team,



We help Software businesses acquire and convert high-quality leads

through targeted campaigns. Your profile shows strong growth potential

— we'd love to show you how we can help.



Would you be open to a quick 15-minute call this week?



Best regards,

XYZ Growth Team

```



---



\## Setup



\*\*1. Clone the repo:\*\*

```bash

git clone https://github.com/Its-Aashifa/ai-sme-lead-scoring-system

cd ai-sme-lead-scoring-system

```



\*\*2. Install dependencies:\*\*

```bash

pip install -r requirements.txt

```



\*\*3. Create `.env` file:\*\*

```

GROQ\_API\_KEY=your-groq-api-key

DATA\_PATH=data/leads.csv

```



\*\*4. Run the pipeline:\*\*

```bash

python main.py

```



---



\## Key Design Decisions



\*\*Modular structure\*\* — ingestion, scoring, and outreach are separate modules. Swapping the LLM provider only requires changing `outreach.py`. Changing the data source only requires changing `ingestion.py`.



\*\*Scoring over ML model\*\* — a rule-based scorer was chosen intentionally for transparency and explainability. Every score can be traced back to specific signals, which is important in a sales context.



\*\*Environment variables\*\* — API keys and file paths live in `.env`, never hardcoded. This prevents accidental credential exposure and makes the system portable across environments.



\*\*Logging over print\*\* — every step is logged with timestamps and severity levels, making debugging and monitoring straightforward in production.



---



\## What I Learned



\- Flat scripts burn API credits on every test run. Modular design lets you test scoring logic for free and only call the LLM when ready.

\- Separation of concerns makes debugging dramatically faster — errors point to one file, not a 200-line script.

\- Config management with `.env` is non-negotiable for any project with API keys.



---



\## Author



Aashifa.A

AI Research Intern Candidate  



