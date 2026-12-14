# 🚚 ParcelPilot AI – Intelligent Operations Support Assistant

**Live Demo:** https://parcelpilo.streamlit.app/  
**GitHub Repository:** https://github.com/kiirty/ParcelPilot_AI

## 📌 Overview

ParcelPilot AI is an AI-powered internal operations support assistant designed to help teams quickly retrieve operational information, access order and account details, understand support policies, and manage ticket escalations.

It combines Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), semantic document search, and Excel-based data retrieval in one interactive chatbot.

## ✨ Key Features

- **AI-Powered Chatbot:** Answers operational questions using Groq LLM.
- **RAG-Based Document Search:** Retrieves relevant information from PDF documents.
- **Semantic Search:** Uses FAISS vector search and Hugging Face embeddings.
- **Order Lookup:** Retrieves order information using order IDs.
- **Account Lookup:** Fetches customer account details.
- **Ticket Management:** Retrieves ticket information.
- **Ticket Escalation:** Supports confirmation-based escalation to Tier-2 Support.
- **Policy Assistance:** Answers questions based on support policies and customer service agreements.
- **Interactive Interface:** Built using Streamlit.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Frontend | Streamlit |
| LLM | Groq |
| AI Framework | LangChain |
| Embeddings | Hugging Face |
| Vector Database | FAISS |
| Document Processing | PyPDF |
| Data Handling | Pandas, OpenPyXL |
| Deployment | Streamlit Community Cloud |
| Version Control | Git, GitHub |

## 🏗️ Project Structure

```text
ParcelPilot_AI/
│
├── app.py
├── tools.py
├── excel_tools.py
├── actions.py
├── escalations.json
├── requirements.txt
├── .gitignore
│
└── data/
    ├── excel/
    │   └── ParcelPilot_Assessment_Data.xlsx
    │
    └── pdfs/
        ├── Support_Policy_v3.pdf
        ├── Support_Policy_v2.pdf
        ├── Cancellation_SOP.pdf
        ├── Operations_Guide.pdf
        └── Customer_Agreements.pdf
```

## ⚙️ How It Works

1. User submits a query through the Streamlit interface.
2. The application identifies whether the query relates to an order, account, ticket, escalation, or general operational information.
3. Excel-based functions retrieve structured operational records.
4. For document-related questions, PDF content is processed into chunks and converted into embeddings.
5. FAISS performs similarity search to retrieve relevant document context.
6. Groq LLM generates an answer using the retrieved context.
7. The response is displayed in the chatbot interface.

## 🚀 Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/kiirty/ParcelPilot_AI.git
cd ParcelPilot_AI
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

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Configure environment variables**

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

**6. Run the application**

```bash
streamlit run app.py
```

## 🔐 Security

- API credentials are stored in environment variables or Streamlit Secrets.
- Sensitive credentials should never be committed to GitHub.
- `.env` should be excluded through `.gitignore`.

## 🌐 Live Application

Try ParcelPilot AI here:

https://parcelpilo.streamlit.app/

## 👩‍💻 Developer

**Kirti Garg**

B.Tech – Computer Science and Engineering

GitHub: https://github.com/kiirty

---

*Built with Python, Generative AI, RAG, and Streamlit.*
