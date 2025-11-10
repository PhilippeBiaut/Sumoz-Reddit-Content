import streamlit as st
import requests
import json
from typing import Optional, Dict, Any

# Configuration de la page
st.set_page_config(
    page_title="Reddit Content Generator",
    page_icon="🤖",
    layout="wide"
)

# Titre de l'application
st.title("🤖 Générateur de Contenu Reddit")
st.markdown("Utilisez z.ai et serper.dev pour créer du contenu Reddit de qualité")

# Sidebar pour les clés API
with st.sidebar:
    st.header("🔑 Configuration API")
    zai_api_key = st.text_input("Clé API z.ai", type="password", help="Votre clé API z.ai")
    serper_api_key = st.text_input("Clé API serper.dev", type="password", help="Votre clé API serper.dev")
    
    st.markdown("---")
    st.markdown("### À propos")
    st.markdown("Cette application vous permet de :")
    st.markdown("- 📝 Rédiger une réponse à un post Reddit")
    st.markdown("- 🔄 Cloner un post Reddit")
    st.markdown("- ✨ Créer un post depuis zéro")


def scrape_url_with_serper(url: str, api_key: str) -> Optional[str]:
    """Scrape une URL avec serper.dev"""
    try:
        scrape_url = f"https://scrape.serper.dev?url={url}&includeMarkdown=true&apiKey={api_key}"
        response = requests.get(scrape_url)
        response.raise_for_status()
        return response.text
    except Exception as e:
        st.error(f"Erreur lors du scraping: {str(e)}")
        return None


def generate_with_zai(messages: list, api_key: str, temperature: float = 1.0, max_tokens: int = 4096) -> Optional[str]:
    """Génère du contenu avec z.ai"""
    try:
        url = "https://api.z.ai/api/paas/v4/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }
        payload = {
            "model": "glm-4.6",
            "messages": messages,
            "thinking": {
                "type": "enabled"
            },
            "max_tokens": max_tokens,
            "temperature": temperature
        }
        
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        result = response.json()
        
        # Extraire le contenu de la réponse
        if "choices" in result and len(result["choices"]) > 0:
            return result["choices"][0]["message"]["content"]
        return None
    except Exception as e:
        st.error(f"Erreur lors de la génération avec z.ai: {str(e)}")
        return None


# Sélection du mode
mode = st.radio(
    "Choisissez votre mode de génération:",
    ["📝 Répondre à un post Reddit", "🔄 Cloner un post Reddit", "✨ Créer un post depuis zéro"],
    horizontal=True
)

st.markdown("---")

# Mode 1: Répondre à un post Reddit
if mode == "📝 Répondre à un post Reddit":
    st.header("📝 Répondre à un post Reddit")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        reddit_url = st.text_input("URL du post Reddit", placeholder="https://reddit.com/r/...")
        
        if st.button("Scraper le post", type="primary"):
            if not serper_api_key:
                st.error("⚠️ Veuillez entrer votre clé API serper.dev")
            elif not reddit_url:
                st.error("⚠️ Veuillez entrer une URL Reddit")
            else:
                with st.spinner("Scraping en cours..."):
                    scraped_content = scrape_url_with_serper(reddit_url, serper_api_key)
                    if scraped_content:
                        st.session_state['scraped_content'] = scraped_content
                        st.success("✅ Post scrapé avec succès!")
    
    with col2:
        response_tone = st.selectbox(
            "Ton de la réponse",
            ["Professionnel", "Amical", "Humoristique", "Informatif", "Empathique"]
        )
        response_length = st.slider("Longueur de la réponse", 50, 500, 200)
    
    if 'scraped_content' in st.session_state:
        with st.expander("📄 Contenu scrapé", expanded=False):
            st.text_area("Contenu", st.session_state['scraped_content'], height=200, disabled=True)
        
        additional_context = st.text_area(
            "Contexte additionnel (optionnel)",
            placeholder="Ajoutez des informations supplémentaires pour personnaliser votre réponse..."
        )
        
        if st.button("🚀 Générer la réponse", type="primary"):
            if not zai_api_key:
                st.error("⚠️ Veuillez entrer votre clé API z.ai")
            else:
                with st.spinner("Génération en cours..."):
                    messages = [
                        {
                            "role": "user",
                            "content": f"""Tu es un expert en rédaction de réponses Reddit. Voici le post original:

{st.session_state['scraped_content']}

Contexte additionnel: {additional_context if additional_context else 'Aucun'}

Rédige une réponse {response_tone.lower()} d'environ {response_length} mots. La réponse doit être engageante, pertinente et apporter de la valeur à la discussion."""
                        }
                    ]
                    
                    generated_response = generate_with_zai(messages, zai_api_key)
                    if generated_response:
                        st.success("✅ Réponse générée!")
                        st.markdown("### 💬 Votre réponse:")
                        st.markdown(generated_response)
                        
                        # Bouton pour copier
                        st.code(generated_response, language=None)

# Mode 2: Cloner un post Reddit
elif mode == "🔄 Cloner un post Reddit":
    st.header("🔄 Cloner un post Reddit")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        reddit_url_clone = st.text_input("URL du post à cloner", placeholder="https://reddit.com/r/...")
        
        if st.button("Scraper le post", type="primary"):
            if not serper_api_key:
                st.error("⚠️ Veuillez entrer votre clé API serper.dev")
            elif not reddit_url_clone:
                st.error("⚠️ Veuillez entrer une URL Reddit")
            else:
                with st.spinner("Scraping en cours..."):
                    scraped_content_clone = scrape_url_with_serper(reddit_url_clone, serper_api_key)
                    if scraped_content_clone:
                        st.session_state['scraped_content_clone'] = scraped_content_clone
                        st.success("✅ Post scrapé avec succès!")
    
    with col2:
        preserve_structure = st.checkbox("Conserver la structure exacte", value=True, help="Garde les titres, paragraphes et formatage identiques")
        creativity = st.slider("Niveau de créativité", 0.0, 2.0, 1.0, 0.1)
    
    if 'scraped_content_clone' in st.session_state:
        with st.expander("📄 Post original", expanded=False):
            st.text_area("Contenu", st.session_state['scraped_content_clone'], height=200, disabled=True)
        
        new_topic = st.text_input(
            "Nouveau sujet pour le post",
            placeholder="Ex: Les meilleures pratiques en Python, Comment débuter en trading, etc."
        )
        
        additional_instructions = st.text_area(
            "Instructions supplémentaires (optionnel)",
            placeholder="Ex: Utilise un ton plus professionnel, ajoute des exemples concrets, etc.",
            height=100
        )
        
        if st.button("🚀 Générer le clone", type="primary"):
            if not zai_api_key:
                st.error("⚠️ Veuillez entrer votre clé API z.ai")
            elif not new_topic:
                st.error("⚠️ Veuillez entrer un nouveau sujet pour le post")
            else:
                with st.spinner("Génération en cours..."):
                    if preserve_structure:
                        prompt = f"""Tu es un expert en création de contenu Reddit. Voici un post original:

{st.session_state['scraped_content_clone']}

MISSION: Rédige un NOUVEAU post sur le sujet suivant: "{new_topic}"

RÈGLES STRICTES:
1. Tu DOIS conserver EXACTEMENT la même structure que le post original:
   - Même nombre de paragraphes
   - Même nombre de titres/sous-titres (si présents)
   - Même formatage (gras, italique, listes, etc.)
   - Même longueur approximative pour chaque section
2. Change COMPLÈTEMENT le contenu pour parler du nouveau sujet
3. Garde le même ton et style d'écriture
4. Le post doit être naturel et engageant pour Reddit

{f'Instructions supplémentaires: {additional_instructions}' if additional_instructions else ''}

Commence directement par le contenu du post, sans introduction."""
                    else:
                        prompt = f"""Tu es un expert en création de contenu Reddit. Voici un post original pour inspiration:

{st.session_state['scraped_content_clone']}

Crée un nouveau post sur le sujet: "{new_topic}"

Inspire-toi du style et du ton du post original, mais crée quelque chose de nouveau et original.

{f'Instructions supplémentaires: {additional_instructions}' if additional_instructions else ''}

Le post doit être engageant et naturel pour Reddit."""
                    
                    messages = [
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                    
                    generated_clone = generate_with_zai(messages, zai_api_key, temperature=creativity)
                    if generated_clone:
                        st.success("✅ Clone généré!")
                        st.markdown("### 📝 Votre nouveau post:")
                        st.markdown(generated_clone)
                        
                        # Bouton pour copier
                        st.code(generated_clone, language=None)

# Mode 3: Créer un post depuis zéro
else:
    st.header("✨ Créer un post Reddit depuis zéro")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        post_title = st.text_input("Titre du post", placeholder="Entrez le titre de votre post...")
        subreddit = st.text_input("Subreddit cible", placeholder="r/exemple")
        reference_url = st.text_input(
            "URL de référence (optionnel)",
            placeholder="https://example.com - Pour enrichir le contenu"
        )
    
    with col2:
        post_type = st.selectbox(
            "Type de post",
            ["Discussion", "Question", "Tutoriel", "Partage d'expérience", "Conseil", "Actualité"]
        )
        post_length = st.selectbox(
            "Longueur du post",
            ["Court (100-200 mots)", "Moyen (200-400 mots)", "Long (400-800 mots)"]
        )
        creativity_level = st.slider("Niveau de créativité", 0.0, 2.0, 1.0, 0.1)
    
    post_description = st.text_area(
        "Description / Points clés à aborder",
        placeholder="Décrivez ce que vous voulez dans votre post, les points importants à mentionner...",
        height=150
    )
    
    if st.button("🚀 Générer le post", type="primary"):
        if not zai_api_key:
            st.error("⚠️ Veuillez entrer votre clé API z.ai")
        elif not post_title or not post_description:
            st.error("⚠️ Veuillez remplir au minimum le titre et la description")
        else:
            with st.spinner("Génération en cours..."):
                # Si une URL de référence est fournie, la scraper d'abord
                reference_content = ""
                if reference_url and serper_api_key:
                    with st.spinner("Scraping de l'URL de référence..."):
                        reference_content = scrape_url_with_serper(reference_url, serper_api_key)
                        if reference_content:
                            st.info("✅ Contenu de référence récupéré")
                
                length_mapping = {
                    "Court (100-200 mots)": "100-200",
                    "Moyen (200-400 mots)": "200-400",
                    "Long (400-800 mots)": "400-800"
                }
                
                messages = [
                    {
                        "role": "user",
                        "content": f"""Tu es un expert en création de contenu Reddit. Crée un post de type "{post_type}" pour le subreddit {subreddit if subreddit else 'général'}.

Titre: {post_title}

Description et points clés:
{post_description}

{f'Contenu de référence à utiliser:{reference_content}' if reference_content else ''}

Longueur: {length_mapping[post_length]} mots

Crée un post Reddit engageant, bien structuré et naturel. Utilise le formatage Reddit approprié (markdown). Le post doit être authentique et apporter de la valeur à la communauté."""
                    }
                ]
                
                generated_post = generate_with_zai(messages, zai_api_key, temperature=creativity_level)
                if generated_post:
                    st.success("✅ Post généré!")
                    st.markdown("### 📝 Votre nouveau post:")
                    st.markdown(f"**Titre:** {post_title}")
                    st.markdown("---")
                    st.markdown(generated_post)
                    
                    # Bouton pour copier
                    st.code(f"Titre: {post_title}\n\n{generated_post}", language=None)

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666;'>
        <p>Créé avec ❤️ en utilisant Streamlit, z.ai et serper.dev</p>
    </div>
    """,
    unsafe_allow_html=True
)
