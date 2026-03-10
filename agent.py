import os
from dotenv import load_dotenv
from vector_store import search_similar  # import search_similar from your vector store
import google.generativeai as genai  # switch to new package

load_dotenv()  # load your .env file
genai.configure(api_key=os.getenv("GENAI_API_KEY"))

model = genai.GenerativeModel("models/gemma-3-12b-it")

SYSTEM_PROMPT = """
Tu es un assistant email.

Pour chaque email :

* Classe-le comme **Important** ou **Non Important**, en tenant compte du fait que je suis actuellement concentré sur la recherche de formation de masters et de stages et je ne considère importants que les emails liés à ça.
* Détecte s’il est **Promotionnel** ou non.
* Suggère une réponse si nécessaire, ou indique **"Pas de réponse nécessaire"**.
* Fournis un court raisonnement.

Réponds dans un format clair comme celui-ci :

Email Classification: Important / Non Important
Promotionnel: Oui / Non
Réponse suggérée: Ta réponse suggérée ici ou "Pas de réponse nécessaire"
Raisonnement: [Ton raisonnement sur la classification ici]
"""

def classify_email(email_text):
    """Classify an email and suggest a reply using the LLM.
    Args:
        email_text: The text content of the email to classify
    Returns:
        A string containing the classification, promotional status, suggested reply, and reasoning.
    """
    response = model.generate_content(
        SYSTEM_PROMPT + "\n\nEmail:\n" + email_text
    )
    return response.text


def chat_with_memory(user_query, conversation_history=None):
    """
    Chat with the LLM while maintaining full conversation context.
    
    Args:
        user_query: The current user question
        conversation_history: List of dicts with 'role' and 'content' keys
                            Example: [{'role': 'user', 'content': '...'}, {'role': 'assistant', 'content': '...'}]
    
    Returns:
        The assistant's response text
    """
    if conversation_history is None:
        conversation_history = []
    
    similar_emails = search_similar(user_query)
    context = "\n\n".join(similar_emails)

    # Build conversation context from history
    conversation_context = ""
    if conversation_history:
        conversation_context = "\n\nConversation passée:\n"
        for item in conversation_history:
            role = "User" if item['role'] == 'user' else "Assistant"
            conversation_context += f"{role}: {item['content']}\n"

    response = model.generate_content(
        f"""
        Tu es un assistant spécialisé dans le traitement des emails. Ton rôle est d’aider l’utilisateur en répondant à ses questions concernant ses emails et en fournissant des analyses basées sur le contenu de ses messages.

Si tu ne disposes pas de suffisamment d’informations dans le contexte ou si tu ne connais pas la réponse, dis que tu ne sais pas. N’invente pas de réponses.

{conversation_context}

Emails passés pertinents à la question de l’utilisateur :
{context}

Requête actuelle de l’utilisateur :
{user_query}
        """
    )

    return response.text