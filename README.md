# 🤖 Générateur de Contenu Reddit

Application Streamlit pour générer du contenu Reddit de qualité en utilisant z.ai et serper.dev.

## 🌟 Fonctionnalités

### 1. 📝 Répondre à un post Reddit
- Scrape un post Reddit existant
- Génère une réponse personnalisée avec différents tons (professionnel, amical, humoristique, etc.)
- Contrôle de la longueur de la réponse

### 2. 🔄 Cloner un post Reddit
- Analyse un post Reddit existant
- Crée un nouveau post similaire avec du contenu original
- Plusieurs styles de clonage disponibles
- Contrôle du niveau de créativité

### 3. ✨ Créer un post depuis zéro
- Création de posts Reddit à partir d'un titre et d'une description
- Support pour différents types de posts (discussion, question, tutoriel, etc.)
- Possibilité d'utiliser une URL de référence pour enrichir le contenu
- Contrôle de la longueur et de la créativité

## 🚀 Installation

1. Clonez ce repository ou téléchargez les fichiers

2. Installez les dépendances:
```bash
pip install -r requirements.txt
```

3. Obtenez vos clés API:
   - **z.ai**: [https://z.ai](https://z.ai) - Pour la génération de contenu IA
   - **serper.dev**: [https://serper.dev](https://serper.dev) - Pour le scraping web

## 💻 Utilisation

1. Lancez l'application:
```bash
streamlit run app.py
```

2. Entrez vos clés API dans la barre latérale

3. Choisissez votre mode de génération:
   - **Répondre à un post**: Collez l'URL d'un post Reddit et générez une réponse
   - **Cloner un post**: Collez l'URL d'un post Reddit et créez une version similaire
   - **Créer depuis zéro**: Remplissez les détails et générez un nouveau post

4. Personnalisez les paramètres selon vos besoins

5. Cliquez sur "Générer" et copiez le résultat!

## 🔑 Configuration des API

### z.ai API
L'application utilise le modèle `glm-4.6` avec les paramètres suivants:
- Thinking mode activé pour une meilleure qualité
- Max tokens: 4096
- Température ajustable selon le mode

### serper.dev API
- Scraping avec support Markdown
- Extraction automatique du contenu des pages web

## 📋 Exemples d'utilisation

### Répondre à un post
1. Copiez l'URL d'un post Reddit
2. Choisissez le ton de votre réponse
3. Ajoutez du contexte si nécessaire
4. Générez et copiez votre réponse

### Cloner un post
1. Copiez l'URL d'un post Reddit populaire
2. Choisissez le style de clonage
3. Optionnellement, changez le sujet
4. Générez votre nouveau post

### Créer depuis zéro
1. Entrez un titre accrocheur
2. Décrivez les points clés à aborder
3. Ajoutez une URL de référence (optionnel)
4. Générez votre post complet

## ⚙️ Paramètres personnalisables

- **Ton de la réponse**: Professionnel, Amical, Humoristique, Informatif, Empathique
- **Longueur**: De 50 à 800 mots
- **Créativité**: Niveau de 0.0 à 2.0
- **Type de post**: Discussion, Question, Tutoriel, etc.

## 🛡️ Sécurité

- Les clés API sont saisies via des champs de type "password"
- Aucune clé n'est stockée dans le code
- Utilisez des variables d'environnement pour plus de sécurité en production

## 📝 Notes

- Assurez-vous d'avoir des crédits suffisants sur vos comptes z.ai et serper.dev
- Le scraping de Reddit fonctionne mieux avec des posts publics
- Respectez les règles de chaque subreddit lors de la publication

## 🤝 Contribution

N'hésitez pas à améliorer cette application et à partager vos suggestions!

## 📄 Licence

Ce projet est libre d'utilisation pour vos besoins personnels et professionnels.
