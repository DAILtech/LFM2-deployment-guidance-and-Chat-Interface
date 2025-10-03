# 🚀 Guide de Déploiement LFM2-350M Chat Interface

[中文版本](DEPLOYMENT.md) | [English](DEPLOYMENT_EN.md) | [日本語](DEPLOYMENT_JA.md) | [한국어](DEPLOYMENT_KO.md) | **Français** | [Español](DEPLOYMENT_ES.md)

---

## 📋 Table des Matières
- [Exigences Système](#exigences-système)
- [Démarrage Rapide](#démarrage-rapide)
- [Installation Détaillée](#installation-détaillée)
- [Options de Configuration](#options-de-configuration)
- [Dépannage](#dépannage)
- [Optimisation des Performances](#optimisation-des-performances)
- [Déploiement en Production](#déploiement-en-production)

---

## 🖥️ Exigences Système

### Exigences Minimales
- **OS**: Windows 10+, Linux, macOS
- **Python**: 3.8+
- **RAM**: 4GB
- **Stockage**: 2GB d'espace libre
- **Réseau**: Pour télécharger les fichiers de modèle

### Configuration Recommandée
- **RAM**: 8GB+
- **GPU**: GPU NVIDIA (optionnel, pour une inférence plus rapide)
- **Stockage**: SSD (chargement plus rapide du modèle)

---

## ⚡ Démarrage Rapide

### 1. Cloner le Dépôt ou Télécharger le Modèle
```bash
# Méthode 1: Télécharger depuis Hugging Face
hf download LiquidAI/LFM2-350M --local-dir LFM2-350M

# Méthode 2: Cloner avec Git
git clone https://huggingface.co/LiquidAI/LFM2-350M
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
Ouvrez votre navigateur et visitez: http://localhost:7860

---

## 🔧 Installation Détaillée

### Étape 1: Configuration de l'Environnement Python

#### Option A: Utiliser Conda (Recommandé)
```bash
# Créer un nouvel environnement
conda create -n lfm2-chat python=3.10
conda activate lfm2-chat

# Installer PyTorch (version CPU)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# Installer PyTorch (version GPU - CUDA 11.8)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

#### Option B: Utiliser un Environnement Virtuel
```bash
# Créer un environnement virtuel
python -m venv lfm2-env

# Activer l'environnement (Windows)
lfm2-env\Scripts\activate

# Activer l'environnement (Linux/macOS)
source lfm2-env/bin/activate
```

### Étape 2: Installer les Dépendances
```bash
# Dépendances principales
pip install transformers>=4.55.0
pip install gradio>=4.0.0
pip install torch>=2.0.0

# Packages d'accélération optionnels
pip install accelerate  # Support multi-GPU
pip install flash-attn  # Flash Attention (nécessite GPU)
```

### Étape 3: Télécharger le Modèle
```bash
# Installer Hugging Face CLI
pip install huggingface_hub

# Télécharger le modèle
huggingface-cli download LiquidAI/LFM2-350M --local-dir ./
```

### Étape 4: Vérifier l'Installation
```bash
python -c "import torch; print('PyTorch:', torch.__version__)"
python -c "import transformers; print('Transformers:', transformers.__version__)"
python -c "import gradio; print('Gradio:', gradio.__version__)"
```

---

## ⚙️ Options de Configuration

### Variables d'Environnement
```bash
# Définir le périphérique (optionnel)
export CUDA_VISIBLE_DEVICES=0  # Utiliser le premier GPU
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True  # Optimisation mémoire
```

### Configuration du Modèle
Modifier dans `gradio_chat.py`:

```python
# Configuration du périphérique
device_map = "auto"        # Allocation automatique du périphérique
# device_map = "cpu"       # Forcer l'utilisation du CPU
# device_map = "cuda:0"    # Utiliser un GPU spécifique

# Configuration de précision
torch_dtype = torch.bfloat16  # Recommandé
# torch_dtype = torch.float16  # Plus économe en mémoire
# torch_dtype = torch.float32  # Précision plus élevée

# Mécanisme d'attention (nécessite GPU compatible)
# attn_implementation = "flash_attention_2"
```

### Configuration Réseau
```python
# Modifier dans demo.launch() dans gradio_chat.py
demo.launch(
    server_name="0.0.0.0",    # Autoriser l'accès externe
    server_port=7860,         # Numéro de port
    share=True,               # Créer un lien public
    auth=("admin", "pass123") # Ajouter l'authentification (optionnel)
)
```

---

## 🛠️ Dépannage

### Problèmes Courants

#### Problème 1: Échec du Chargement du Modèle
```
Erreur: OSError: [Errno 2] No such file or directory
```
**Solution**:
```bash
# S'assurer que les fichiers de modèle existent
ls -la *.safetensors config.json tokenizer.json

# Retélécharger le modèle
hf download LiquidAI/LFM2-350M --local-dir ./
```

#### Problème 2: Manque de Mémoire
```
Erreur: RuntimeError: CUDA out of memory
```
**Solution**:
```python
# Méthode 1: Réduire la précision
torch_dtype = torch.float16  # Remplacer bfloat16

# Méthode 2: Utiliser le CPU
device_map = "cpu"

# Méthode 3: Réduire max_tokens
max_tokens = 256  # Réduire de 512
```

#### Problème 3: Échec du Lancement de Gradio
```
Erreur: ImportError: No module named 'gradio'
```
**Solution**:
```bash
# Mettre à niveau pip
pip install --upgrade pip

# Réinstaller gradio
pip install gradio>=4.0.0

# Vérifier les conflits de version
pip list | grep gradio
```

---

## 🚀 Optimisation des Performances

### 1. Quantification du Modèle (Optionnel)
```python
# Quantification 8-bit
from transformers import BitsAndBytesConfig

quantization_config = BitsAndBytesConfig(
    load_in_8bit=True,
    llm_int8_threshold=6.0,
)

model = AutoModelForCausalLM.from_pretrained(
    ".",
    quantization_config=quantization_config,
    device_map="auto"
)
```

### 2. Optimisation de Compilation (PyTorch 2.0+)
```python
# Compiler le modèle pour de meilleures performances
model = torch.compile(model)
```

### 3. Optimisation du Cache
```python
# Activer le cache KV
model.config.use_cache = True

# Préallouer le cache
model.generation_config.cache_implementation = "static"
```

---

## 🌐 Déploiement en Production

### Déploiement Docker
```dockerfile
# Dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 7860

CMD ["python", "gradio_chat.py"]
```

```bash
# Construire et exécuter
docker build -t lfm2-chat .
docker run -p 7860:7860 lfm2-chat
```

### Proxy Inverse Nginx
```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://127.0.0.1:7860;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Gestion des Processus (Systemd)
```ini
# /etc/systemd/system/lfm2-chat.service
[Unit]
Description=LFM2 Chat Interface
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/LFM2-350M
ExecStart=/home/ubuntu/lfm2-env/bin/python gradio_chat.py
Restart=always

[Install]
WantedBy=multi-user.target
```

---

## 📞 Obtenir de l'Aide

- **Documentation Officielle**: https://huggingface.co/LiquidAI/LFM2-350M
- **Documentation Gradio**: https://gradio.app/docs/
- **Signaler des Problèmes**: Créer une GitHub Issue
- **Communauté**: Forums Hugging Face

---

✨ **Bon Chat!**

