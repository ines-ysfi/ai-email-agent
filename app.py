import streamlit as st
from gmail_utils import authenticate_gmail, get_recent_emails, logout_gmail
from vector_store import store_email, update_classification
from agent import classify_email, chat_with_memory

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(
    page_title="AI Email Agent",
    page_icon="📧",
    layout="wide"
)

st.title("📧 Agent IA Gmail (Gemini)")

# ---------------- AUTH SECTION ---------------- #
if "gmail_service" not in st.session_state:
    if st.button("Login à Gmail"):
        logout_gmail()  # ensure no stale token
        st.session_state.gmail_service = authenticate_gmail()
        st.success("Vous êtes connectés!")
else:
    top_col1, top_col2 = st.columns([0.9, 0.1])
    with top_col2:
        if st.button("🚪 Logout", use_container_width=True):
            logout_gmail()
            del st.session_state.gmail_service
            st.success("Vous êtes déconnectés!")
            st.rerun()

# ---------------- SESSION STATE INIT ---------------- #
if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []

if "fetched_emails" not in st.session_state:
    st.session_state.fetched_emails = []

# ---------------- MAIN APP (AFTER LOGIN) ---------------- #
if "gmail_service" in st.session_state:

    # Create 2-column layout
    left_col, right_col = st.columns([1.2, 1])

    # =====================================================
    # LEFT COLUMN — EMAILS + CLASSIFICATION
    # =====================================================
    with left_col:

        st.header("📥 Boîte de Réception")

        if st.button("Récupérer les Emails Récents", use_container_width=True):
            st.session_state.fetched_emails = get_recent_emails(
                st.session_state.gmail_service,
                max_results=3
            )

        for email in st.session_state.fetched_emails:
            with st.container(border=True):
                st.subheader(email["subject"])
                st.caption(f"📬 From: {email['sender']}  |  🕐 {email['date']}")

                body = email["body"].strip()
                if body:
                    st.write(body[:200] + "..." if len(body) > 200 else body)
                else:
                    st.warning("Pas de contenu lisible trouvé dans cet email.")

                metadata = store_email(email)

                stored_classification = metadata.get("classification")

                if stored_classification:
                    result = stored_classification
                else:
                    with st.spinner("Classification en cours..."):
                        result = classify_email(email["subject"] + "\n" + body)

                    update_classification(email["id"], result)

                st.markdown("**🤖 Analyse IA**")
                st.code(result)

    # =====================================================
    # RIGHT COLUMN — CHATBOT
    # =====================================================
    with right_col:

        st.header("💬 Discuter avec votre Chatbot Email")

        # ---------------- RESET CHAT BUTTON ---------------- #
        if st.button("🧹 Réinitialiser le Chat", use_container_width=True):
            st.session_state.conversation_history = []
            st.info("Le chat a été réinitialisé !")

        # Display chat history as real chat bubbles
        for message in st.session_state.conversation_history:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # Chat input at bottom
        user_query = st.chat_input("Posez une question sur vos emails...")

        if user_query:
            # Display user message immediately
            with st.chat_message("user"):
                st.markdown(user_query)

            with st.spinner("Réflexion en cours..."):
                response = chat_with_memory(
                    user_query,
                    st.session_state.conversation_history
                )

            # Store in memory
            st.session_state.conversation_history.append(
                {"role": "user", "content": user_query}
            )
            st.session_state.conversation_history.append(
                {"role": "assistant", "content": response}
            )

            # Display assistant response
            with st.chat_message("assistant"):
                st.markdown(response)