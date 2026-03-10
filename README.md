# 📧 AI Email Agent

Un assistant Gmail alimenté par l'IA qui analyse et classe vos emails, détecte les messages importants ou promotionnels, et suggère des réponses en utilisant l'API Google Gemini et une base de données vectorielle pour la mémoire contextuelle.

## 🌟 Caractéristiques

- **Classification intelligente des emails** - Les emails sont automatiquement classifiés comme Important/Non Important en fonction de votre contexte
- **Détection des emails promotionnels** - Identifie automatiquement les emails marketing
- **Suggestions de réponses** - L'IA propose des réponses appropriées ou indique si aucune réponse n'est nécessaire
- **Chat avec mémoire** - Posez des questions sur vos emails et obtenez des réponses basées sur votre historique d'emails
- **Authentification persistante** - Restez connecté sans vous reconnecter à chaque fois
- **Recherche sémantique** - Retrouvez les emails pertinents grâce à une base de données vectorielle

## 🛠️ Technologie

- **Framework UI**: [Streamlit](https://streamlit.io/)
- **API LLM**: [Google Generative AI (Gemini)](https://ai.google.dev/)
- **Gmail API**: [Google API Python Client](https://github.com/googleapis/google-api-python-client)
- **Base de données vectorielle**: [ChromaDB](https://www.trychroma.com/)
- **Gestionnaire de dépendances**: [uv](https://github.com/astral-sh/uv)

## 📋 Prérequis

- Python 3.11+
- `uv` (gestionnaire de dépendances)
- Compte Google avec Gmail activé
- Clé API Google Generative AI
- Projet Google Cloud avec Gmail API activée

## 🚀 Installation

### 1. Cloner le repository

```bash
git clone https://github.com/ines-ysfi/ai-email-agent.git
cd ai-email-agent
```

### 2. Configurer les variables d'environnement

Créez un fichier `.env` en copiant le fichier exemple:

```bash
cp .env.example .env
```

Puis éditez `.env` et remplissez vos clés API:

```env
# Obtenez votre clé API Gemini sur: https://aistudio.google.com/app/apikey
GOOGLE_API_KEY=votre_clé_api_ici

# Chemin vers votre fichier credentials.json (optionnel)
GOOGLE_CREDENTIALS_PATH=credentials.json
```

### 3. Configurer les credentials Gmail

1. Créez un projet sur [Google Cloud Console](https://console.cloud.google.com/)
2. Activez la Gmail API
3. Créez des credentials OAuth 2.0 (type: Application de bureau)
4. Téléchargez le fichier `credentials.json`
5. Placez-le dans le dossier du projet ou définissez le chemin dans `.env`

### 4. Installer les dépendances

```bash
uv sync
```

## 💻 Utilisation

### Lancer l'application

```bash
uv run streamlit run app.py
```

L'application ouvrira automatiquement dans votre navigateur à `http://localhost:8501`

### Fonctionnalités principales

#### 1. **Login Gmail**
- Cliquez sur "Login to Gmail"
- Autorisez l'application à accéder à vos emails
- Vous resterez connecté pour les prochaines sessions

#### 2. **Récupérer les emails récents**
- Cliquez sur "Fetch Recent Emails"
- Les 3 derniers emails seront affichés avec:
  - Sujet, expéditeur et date
  - Classification (Important/Non Important)
  - Détection si c'est promotionnel
  - Suggestion de réponse

#### 3. **Chat avec votre historique d'emails**
- Posez des questions sur vos emails
- L'IA recherchera les emails pertinents
- Obtenez des réponses contextualisées basées sur votre historique

#### 4. **Logout**
- Cliquez sur le bouton "🚪 Logout" pour vous déconnecter
- Votre session sera supprimée

## 📁 Structure du projet

```
ai-email-agent/
├── app.py                  # Application Streamlit principale
├── agent.py               # Logique de classification et chat avec l'IA
├── gmail_utils.py         # Utilitaires pour l'authentification et récupération d'emails
├── vector_store.py        # Gestion de la base de données vectorielle
├── pyproject.toml         # Dépendances du projet
├── .env.example           # Exemple de configuration
├── README.md              # Ce fichier
└── credentials.json       # Credentials Gmail (à ajouter localement)
```

## 🔒 Sécurité

- Les clés API sont stockées dans un fichier `.env` qui est exclu du git
- Les tokens d'authentification Gmail sont sauvegardés localement dans `token.json`
- Les credentials sensibles ne sont jamais commitées sur GitHub
- Assurez-vous que `.env`, `credentials.json` et `token.json` sont dans votre `.gitignore`

## 🤝 Contribution

Les contributions sont les bienvenues! N'hésitez pas à:
- Ouvrir des issues pour les bugs
- Proposer des améliorations
- Soumettre des pull requests

## 📝 Licence

Ce projet est sous licence MIT - voir le fichier LICENSE pour plus de détails.

## 🆘 Dépannage

### Erreur: "GOOGLE_API_KEY environment variable not set"
- Vérifiez que votre fichier `.env` existe et contient votre clé API
- Assurez-vous que `python-dotenv` est installé: `uv sync`

### Erreur: "Credentials file not found"
- Vérifiez que votre fichier `credentials.json` est dans le bon dossier
- Ou définissez le chemin correct dans la variable `GOOGLE_CREDENTIALS_PATH` du `.env`

### L'application met du temps à se charger
- La première récupération d'emails peut prendre quelques secondes
- La création de la base vectorielle peut être longue les premières fois

## 📧 Contact

Pour toute question, n'hésitez pas à ouvrir une issue sur GitHub.

---

Fait par [ines-ysfi](https://github.com/ines-ysfi)
