# 🤖 Interface de Chat Interactive LFM2-350M

[English](README_EN.md) | [中文](README_ZH.md) | [日本語](README_JA.md) | [한국어](README_KO.md) | **Français** | [Español](README_ES.md)

![LFM2-350M](https://img.shields.io/badge/Modèle-LFM2--350M-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![Gradio](https://img.shields.io/badge/Interface-Gradio-orange)
![License](https://img.shields.io/badge/Licence-LFM--1.0-red)

---

## 🌟 Fonctionnalités

- **🚀 Inférence Rapide** - Entraînement 3x plus rapide, décodage 2x plus rapide sur CPU vs Qwen3
- **🌍 Multilingue** - Support de 8 langues : FR, EN, ZH, JA, KO, DE, AR, ES
- **💡 Chat Intelligent** - Parfait pour l'écriture créative, l'extraction de données, les tâches RAG
- **⚡ Optimisé Edge** - Efficace sur CPU/GPU/NPU pour déploiement mobile, portable, véhicule
- **🎨 Interface Magnifique** - Interface web Gradio moderne avec paramètres en temps réel
- **🔧 Installation Facile** - Installation et déploiement en un clic

---

## 📸 Captures d'Écran

### Interface de Chat Principale
![Interface Chat](https://via.placeholder.com/800x400/1e3a8a/ffffff?text=Interface+de+Chat+LFM2-350M)

### Contrôles des Paramètres
![Paramètres](https://via.placeholder.com/400x600/059669/ffffff?text=Paramètres+en+Temps+Réel)

---

## 🚀 Démarrage Rapide

### 1. Télécharger le Modèle
```bash
# Utiliser Hugging Face CLI (recommandé)
hf download LiquidAI/LFM2-350M --local-dir LFM2-350M
cd LFM2-350M

# Ou cloner avec git
git clone https://huggingface.co/LiquidAI/LFM2-350M
cd LFM2-350M
```

### 2. Installer les Dépendances
```bash
pip install torch transformers gradio accelerate
```

### 3. Lancer l'Interface
```bash
python gradio_chat.py
```

### 4. Accéder à l'Interface
Ouvrir le navigateur : **http://localhost:7860**

---

## 💬 Exemples d'Utilisation

### Conversation Basique
```
Utilisateur : Qu'est-ce que l'intelligence artificielle ?
Assistant : L'intelligence artificielle (IA) est une branche de l'informatique qui vise à créer des machines capables d'effectuer des tâches nécessitant habituellement l'intelligence humaine...
```

### Écriture Créative
```
Utilisateur : Écris un court poème sur le printemps
Assistant : Les cerisiers en fleurs,
Brise douce dans les feuilles vertes,
La vie s'éveille fraîche.
```

### Support Multilingue
```
Utilisateur : What is quantum computing?
Assistant : Quantum computing is a type of computation that harnesses quantum mechanics...

Utilisateur : 什么是机器学习？
Assistant : 机器学习是人工智能的一个分支，它使计算机能够从数据中学习...
```

---

## 🛠️ Fonctionnalités de l'Interface

### 🎯 Paramètres Temps Réel
- **Temperature** (0.1-2.0) - Contrôler la créativité
- **Max Tokens** (50-1000) - Longueur de la réponse
- **Min P** (0.01-0.5) - Précision de sortie
- **Repetition Penalty** (1.0-1.5) - Éviter les répétitions
- **System Prompt** - Personnaliser le comportement de l'IA

### 🔄 Contrôles Interactifs
- **Effacer l'Historique** - Réinitialiser la conversation
- **Recharger le Modèle** - Actualiser l'état du modèle
- **Questions Exemples** - Modèles de démarrage rapide
- **Préréglages** - Paramètres optimisés

### 📱 Design Responsive
- Bulles de chat modernes
- Indicateurs de frappe en temps réel
- Interface compatible mobile
- Support thème sombre/clair

---

## 📊 Informations sur le Modèle

| Propriété | Valeur |
|-----------|---------|
| **Nom du Modèle** | LiquidAI LFM2-350M |
| **Paramètres** | 354M |
| **Architecture** | 16 couches (10 conv + 6 attention) |
| **Longueur Contexte** | 32,768 tokens |
| **Vocabulaire** | 65,536 tokens |
| **Précision** | bfloat16 |
| **Langues** | FR, EN, ZH, JA, KO, DE, AR, ES |

---

## 🎯 Cas d'Usage

### 💼 Applications Business
- **Support Client** - Systèmes Q&A automatisés
- **Création de Contenu** - Copy marketing, blogs, réseaux sociaux
- **Analyse de Données** - Extraction d'insights de documents
- **Traduction** - Communication multilingue

### 🎓 Usage Éducatif
- **Tutorat** - Assistance d'apprentissage personnalisée
- **Apprentissage des Langues** - Pratique de conversation
- **Recherche** - Synthèse d'information
- **Écriture Créative** - Génération d'histoires et poèmes

### 🔬 Développement & Recherche
- **Systèmes RAG** - Génération augmentée par récupération
- **Chatbots** - Développement d'IA conversationnelle
- **Déploiement Edge** - Applications mobiles et IoT
- **Fine-tuning** - Adaptation domaine personnalisé

---

## 📋 Prérequis Système

### Exigences Minimales
- **OS** : Windows 10+, Linux, macOS
- **Python** : 3.8+
- **RAM** : 4GB
- **Stockage** : 2GB d'espace disponible

### Recommandé
- **RAM** : 8GB+ pour de meilleures performances
- **GPU** : GPU NVIDIA pour inférence plus rapide
- **Stockage** : SSD pour chargement plus rapide

---

## 🔧 Configuration

### Variables d'Environnement
```bash
# Configuration GPU
export CUDA_VISIBLE_DEVICES=0

# Optimisation mémoire
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
```

### Paramètres du Modèle
```python
# Options de précision
torch_dtype = torch.bfloat16  # Recommandé
torch_dtype = torch.float16   # Économe en mémoire
torch_dtype = torch.float32   # Haute précision

# Options de périphérique
device_map = "auto"    # Allocation automatique
device_map = "cpu"     # CPU seulement
device_map = "cuda:0"  # GPU spécifique
```

---

## 📚 Documentation

- **[Guide de Déploiement](DEPLOYMENT_FR.md)** - Instructions d'installation complètes
- **[Dépannage](DEPLOYMENT_FR.md#dépannage)** - Problèmes courants et solutions
- **[Conseils Performance](DEPLOYMENT_FR.md#optimisation-des-performances)** - Guide d'optimisation
- **[Déploiement Production](DEPLOYMENT_FR.md#déploiement-en-production)** - Configuration production

---

## 🤝 Contribution

Les contributions sont les bienvenues ! Voici comment vous pouvez aider :

1. **🐛 Signaler des Bugs** - Soumettre des rapports de problème détaillés
2. **✨ Suggérer des Fonctionnalités** - Proposer de nouvelles fonctionnalités
3. **📖 Améliorer la Doc** - Améliorer la documentation
4. **🔧 Soumettre des PRs** - Améliorations de code et corrections

### Configuration de Développement
```bash
# Cloner le dépôt
git clone <your-fork>
cd LFM2-350M

# Installer les dépendances dev
pip install -e .[dev]

# Lancer les tests
pytest tests/

# Formater le code
black gradio_chat.py
```

---

## 📄 Licence

Ce projet est sous licence **LFM Open License v1.0**. Voir [LICENSE](LICENSE) pour les détails.

---

## 🙏 Remerciements

- **[Liquid AI](https://www.liquid.ai/)** - Pour l'incroyable modèle LFM2-350M
- **[Hugging Face](https://huggingface.co/)** - Pour la bibliothèque transformers et l'hébergement de modèles
- **[Gradio](https://gradio.app/)** - Pour le magnifique framework d'interface web
- **Contributeurs Communauté** - Pour les tests et commentaires

---

## 📞 Support

- **🌐 Site Officiel** : https://www.liquid.ai/
- **📖 Carte Modèle** : https://huggingface.co/LiquidAI/LFM2-350M
- **💬 Communauté** : Discussions Hugging Face
- **🐛 Problèmes** : GitHub Issues

---

## ⭐ Historique des Étoiles

Si vous trouvez ce projet utile, merci de lui donner une étoile !

[![Star History Chart](https://api.star-history.com/svg?repos=your-username/lfm2-chat&type=Date)](https://star-history.com/#your-username/lfm2-chat&Date)

---

**Fait avec ❤️ pour la Communauté IA**

*Découvrez la puissance de l'IA edge avec LFM2-350M !*

