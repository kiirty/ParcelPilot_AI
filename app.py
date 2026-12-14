
import streamlit as st
import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from tools import search_documents
from excel_tools import get_order, get_account, get_ticket

# Load environment variables
load_dotenv()

# ---------------- Page Configuration ---------------- #

st.set_page_config(
    page_title="ParcelPilot AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 ParcelPilot AI Support Agent")
st.caption("Internal Operations Support Chatbot")

# ---------------- Groq Configuration ---------------- #

api_key = os.getenv("GROQ_API_KEY")

@st.cache_resource
def initialize_llm(key):
    return ChatGroq(
        model="openai/gpt-oss-120b",
        groq_api_key=key,
        temperature=0.2,
        max_tokens=1024
    )

llm = None

if api_key:
    try:
        llm = initialize_llm(api_key)
    except Exception as e:
        st.error(f"Groq initialization failed: {e}")
else:
    st.warning("GROQ_API_KEY missing in .env file.")

# ---------------- Session State ---------------- #

if "messages" not in st.session_state:
    st.session_state.messages = [{
        "role": "assistant",
        "content": "👋 Hello! Ask me about orders, tickets, policies or agreements."
    }]

if "pending_ticket" not in st.session_state:
    st.session_state.pending_ticket = None

# ---------------- Chat History ---------------- #

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------------- Escalation ---------------- #

if st.session_state.pending_ticket:

    ticket = st.session_state.pending_ticket

    st.warning(f"Create escalation for **{ticket}**?")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("✅ Confirm Escalation", use_container_width=True):

            st.session_state.messages.append({
                "role": "assistant",
                "content": (
                    f"## ✅ Escalation Created\n\n"
                    f"Ticket **{ticket}** has been successfully "
                    "escalated to Tier-2 Support."
                )
            })

            st.session_state.pending_ticket = None
            st.rerun()

    with col2:
        if st.button("❌ Cancel", use_container_width=True):

            st.session_state.messages.append({
                "role": "assistant",
                "content": "Escalation cancelled."
            })

            st.session_state.pending_ticket = None
            st.rerun()

# ---------------- User Input ---------------- #

prompt = st.chat_input("Ask your question...")

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    upper = prompt.strip().upper()

    try:

        # Order Lookup
        if upper.startswith("ORD-"):
            reply = get_order(upper)

        # Account Lookup
        elif upper.startswith("ACCT-"):
            reply = get_account(upper)

        # Ticket Lookup
        elif upper.startswith("TKT-"):
            reply = get_ticket(upper)

        # Escalation
        elif upper.startswith("ESCALATE"):

            ticket = upper.replace("ESCALATE", "", 1).strip()

            if not ticket.startswith("TKT-"):
                reply = "❌ Invalid Ticket ID. Example: ESCALATE TKT-501"

            else:
                ticket_details = get_ticket(ticket)

                if not ticket_details or "not found" in str(ticket_details).lower():
                    reply = f"❌ Ticket {ticket} was not found."

                else:
                    st.session_state.pending_ticket = ticket
                    reply = (
                        f"Escalation prepared for **{ticket}**.\n\n"
                        "Click **✅ Confirm Escalation** above."
                    )

        # General AI Questions
        else:

            if llm is None:
                reply = "❌ Groq is not configured. Check your .env file."

            else:

                # Retrieve relevant PDF context
                context = search_documents(prompt)

                if not context.strip():

                    reply = (
                        "I could not find relevant information "
                        "in the available documents."
                    )

                else:

                    final_prompt = f"""
You are ParcelPilot AI, an internal operations support assistant.

RULES:
1. Answer only using the supplied context.
2. Do not invent policies, order details or agreements.
3. If information is missing, clearly say so.
4. Give clear, professional and concise answers.
5. Use bullet points when explaining multiple items.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{prompt}

ANSWER:
"""

                    response = llm.invoke(final_prompt)

                    if isinstance(response.content, list):
                        reply = "\n".join(
                            part.get("text", "")
                            for part in response.content
                            if isinstance(part, dict)
                            and part.get("type") == "text"
                        )
                    else:
                        reply = str(response.content)

        # Save Assistant Response
        st.session_state.messages.append({
            "role": "assistant",
            "content": str(reply)
        })

        st.rerun()

    except Exception as e:

        error = str(e)
        error_upper = error.upper()

        if "429" in error or "RATE_LIMIT" in error_upper:
            reply = (
                "⚠️ Groq rate limit reached. "
                "Please wait and try again."
            )

        elif "401" in error or "UNAUTHENTICATED" in error_upper:
            reply = "❌ Authentication failed. Check your Groq API key."

        elif "403" in error or "PERMISSION_DENIED" in error_upper:
            reply = "❌ API permission denied."

        else:
            reply = f"❌ Error: {error}"

        st.session_state.messages.append({
            "role": "assistant",
            "content": reply
        })

        st.rerun()
