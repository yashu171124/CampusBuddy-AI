import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="CampusBuddy AI", page_icon="🎓", layout="wide")

st.markdown("""
<style>

/* ============================================
   CAMPUSBUDDY - PREMIUM MIDNIGHT BLUE UI
   ============================================ */

:root {
    --bg: #080F1D;
    --sidebar: #0E1A2D;
    --surface: #14243B;
    --surface2: #1B304C;
    --surface3: #233D5D;
    --border: #304967;
    --accent: #38BDF8;
    --accent-hover: #0EA5E9;
    --text: #F1F5F9;
    --muted: #A8B8CC;
}

/* Main application */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
}

/* Top header */
[data-testid="stHeader"] {
    background-color: var(--bg) !important;
}

/* Main content */
[data-testid="stMainBlockContainer"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: var(--sidebar) !important;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: var(--text) !important;
}

/* General text */
.stApp p,
.stApp li,
.stApp label,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp strong {
    color: var(--text) !important;
}

.stApp h1,
.stApp h2,
.stApp h3 {
    font-weight: 700 !important;
}

/* Secondary text */
.stApp small,
[data-testid="stCaptionContainer"] {
    color: var(--muted) !important;
}

/* ============================================
   TABLES
   ============================================ */

.stApp table {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    border-collapse: collapse !important;
}

.stApp table th {
    background: var(--surface3) !important;
    color: #FFFFFF !important;
    border: 1px solid var(--border) !important;
    padding: 12px !important;
}

.stApp table td {
    background: var(--surface) !important;
    color: var(--text) !important;
    border: 1px solid var(--border) !important;
    padding: 10px !important;
}

.stApp table tbody tr:nth-child(even) td {
    background: var(--surface2) !important;
}

.stApp table tbody tr:hover td {
    background: #294663 !important;
}

/* ============================================
   CHAT INPUT - IMPORTANT FIX
   ============================================ */

/* Bottom container */
[data-testid="stBottom"],
[data-testid="stBottomBlockContainer"] {
    background-color: var(--bg) !important;
}

/* Chat input outer box */
[data-testid="stChatInput"] {
    background-color: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 14px !important;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.25) !important;
}

/* Chat input inner container */
[data-testid="stChatInput"] > div {
    background-color: var(--surface) !important;
    border-radius: 14px !important;
}

/* ACTUAL TYPING AREA */
[data-testid="stChatInput"] textarea,
[data-testid="stChatInput"] textarea:focus {
    background-color: transparent !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    caret-color: var(--accent) !important;
    font-size: 16px !important;
    font-weight: 500 !important;
    border: none !important;
    box-shadow: none !important;
    outline: none !important;
}

/* Placeholder */
[data-testid="stChatInput"] textarea::placeholder {
    color: #A8B8CC !important;
    -webkit-text-fill-color: #A8B8CC !important;
    opacity: 1 !important;
}

/* Chat input focus */
[data-testid="stChatInput"]:focus-within {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.15) !important;
}

/* Send button */
[data-testid="stChatInput"] button {
    background-color: #1769AA !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 9px !important;
}

[data-testid="stChatInput"] button:hover {
    background-color: var(--accent-hover) !important;
}

/* ============================================
   SIDEBAR INPUTS AND SELECT BOXES
   ============================================ */

.stApp input,
.stApp textarea {
    background-color: var(--surface) !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    caret-color: var(--accent) !important;
    border-color: var(--border) !important;
}

.stApp input::placeholder,
.stApp textarea::placeholder {
    color: var(--muted) !important;
    -webkit-text-fill-color: var(--muted) !important;
}

[data-baseweb="select"] > div {
    background-color: var(--surface) !important;
    color: #FFFFFF !important;
    border-color: var(--border) !important;
}

[data-baseweb="select"] * {
    color: #FFFFFF !important;
}

/* ============================================
   BUTTONS
   ============================================ */

.stApp button {
    background-color: #1769AA;
    color: #FFFFFF !important;
    border: 1px solid #287DBB;
    border-radius: 9px;
    transition: 0.2s ease;
}

.stApp button:hover {
    background-color: var(--accent-hover) !important;
    border-color: var(--accent) !important;
}

/* ============================================
   MARKDOWN AND CODE
   ============================================ */

.stApp code {
    background-color: #203955 !important;
    color: #7DD3FC !important;
    border-radius: 5px;
    padding: 2px 5px;
}

.stApp pre {
    background-color: #0C192B !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
}

.stApp pre code {
    background: transparent !important;
    color: #E2E8F0 !important;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 12px !important;
}

/* Links */
.stApp a {
    color: var(--accent) !important;
}

/* Dividers */
.stApp hr {
    border-color: var(--border) !important;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-track {
    background: var(--bg);
}

::-webkit-scrollbar-thumb {
    background: #35516F;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: #52769C;
}

</style>
""", unsafe_allow_html=True)

PROVIDERS = {
    "xAI (Grok)": "https://api.x.ai/v1",
    "OpenAI": "https://api.openai.com/v1",
    "Groq": "https://api.groq.com/openai/v1",
    "OpenRouter": "https://openrouter.ai/api/v1",
    "Together AI": "https://api.together.xyz/v1",
    "Custom OpenAI-compatible API": ""
}

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.markdown("## 🎓 CampusBuddy")
    st.caption("Your student-life co-pilot")
    st.markdown("---")
    st.markdown("### AI provider settings")
    provider = st.selectbox("Choose API provider", list(PROVIDERS.keys()), index=0)
    default_base = PROVIDERS[provider]
    base_url = st.text_input("API Base URL", value=default_base,
                             placeholder="https://your-provider.com/v1",
                             help="For Custom, enter the provider's OpenAI-compatible API endpoint.")
    env_key = os.getenv("AI_API_KEY") or os.getenv("XAI_API_KEY") or os.getenv("OPENAI_API_KEY") or ""
    api_key = st.text_input("API key", value=env_key, type="password",
                            placeholder="Paste your provider API key")
    default_model = os.getenv("AI_MODEL", "grok-4.7" if provider == "xAI (Grok)" else "")
    model = st.text_input("Model name", value=default_model,
                          placeholder="Enter the exact model ID from your provider")
    st.caption("Your key is used for this session and is not written into app.py.")
    st.markdown("---")
    st.markdown("**What CampusBuddy can do**")
    st.markdown("- Explain academic concepts\n- Draft emails to faculty\n- Plan study schedules\n- Guide projects and placement preparation\n- Answer general campus questions")
    st.markdown("---")
    if st.button("🧹 Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

st.markdown("""
<div class="hero">
  <h1>🎓 CampusBuddy AI</h1>
  <p>A smart campus assistant that turns confusing student questions into clear, actionable next steps.</p>
  <span class="pill">Multi-provider AI</span><span class="pill">Context-aware chat</span><span class="pill">Student-focused</span>
</div>
""", unsafe_allow_html=True)

SYSTEM_PROMPT = """You are CampusBuddy, a friendly, reliable AI assistant for college students.
Help with academics, campus life, projects, internships, placements and communication.
Explain in simple student-friendly language, using examples and numbered steps when useful.
For study plans, make realistic schedules with breaks and measurable tasks.
Never invent college-specific rules, deadlines, fees, contacts, events or policies; say when information must be verified.
For technical help, provide working code and explain how to run it.
Be encouraging, clear and concise. Distinguish confirmed facts from suggestions.
"""

if not api_key.strip():
    st.info("Choose an AI provider in the sidebar and paste its API key to start chatting.")
elif not base_url.strip():
    st.info("Enter the API Base URL for the selected provider.")
elif not model.strip():
    st.info("Enter the exact model name supported by your selected provider.")
else:
    client = OpenAI(api_key=api_key.strip(), base_url=base_url.strip().rstrip("/") + "/")

    if not st.session_state.messages:
        st.markdown("### Try asking")
        prompts = [
            "Make me a 7-day Python interview preparation plan.",
            "Explain generative AI like I'm presenting it to my lecturer.",
            "Suggest a unique final-year AI project with modules.",
            "Write a polite email asking my professor for project feedback."
        ]
        cols = st.columns(2)
        for i, prompt in enumerate(prompts):
            if cols[i % 2].button(prompt, key=f"prompt_{i}", use_container_width=True):
                st.session_state.pending_prompt = prompt
                st.rerun()

    for message in st.session_state.messages:
        with st.chat_message(message["role"], avatar="🧑‍🎓" if message["role"] == "user" else "🎓"):
            st.markdown(message["content"])

    user_prompt = st.chat_input("Ask CampusBuddy anything about college, learning or your career…")
    if not user_prompt and st.session_state.get("pending_prompt"):
        user_prompt = st.session_state.pop("pending_prompt")

    if user_prompt:
        st.session_state.messages.append({"role": "user", "content": user_prompt})
        with st.chat_message("user", avatar="🧑‍🎓"):
            st.markdown(user_prompt)

        with st.chat_message("assistant", avatar="🎓"):
            placeholder = st.empty()
            try:
                completion = client.chat.completions.create(
                    model=model.strip(),
                    messages=[{"role": "system", "content": SYSTEM_PROMPT}] + st.session_state.messages,
                    temperature=0.7,
                    max_tokens=1600,
                )
                answer = completion.choices[0].message.content or "The provider returned an empty response. Please try again."
                placeholder.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as exc:
                placeholder.error("The selected AI provider could not complete the request.")
                st.error(f"Error details: {exc}")
                st.info("Check the API key, base URL, model ID, account credits and whether the provider supports the OpenAI-compatible Chat Completions endpoint.")
                # Remove failed user turn so it is not resent as part of the next request.
                if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
                    st.session_state.messages.pop()
