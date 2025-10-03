# 🚀 LFM2-350M Chat Interface Deployment Guide

[中文版本](DEPLOYMENT.md) | **English** | [日本語](DEPLOYMENT_JA.md) | [한국어](DEPLOYMENT_KO.md) | [Français](DEPLOYMENT_FR.md) | [Español](DEPLOYMENT_ES.md)

---

## 📋 Table of Contents
- [System Requirements](#system-requirements)
- [Quick Start](#quick-start)
- [Detailed Installation](#detailed-installation)
- [Configuration Options](#configuration-options)
- [Troubleshooting](#troubleshooting)
- [Performance Optimization](#performance-optimization)
- [Production Deployment](#production-deployment)

---

## 🖥️ System Requirements

### Minimum Requirements
- **OS**: Windows 10+, Linux, macOS
- **Python**: 3.8+
- **RAM**: 4GB
- **Storage**: 2GB available space
- **Network**: For downloading model files

### Recommended Configuration
- **RAM**: 8GB+
- **GPU**: NVIDIA GPU (optional, for faster inference)
- **Storage**: SSD (faster model loading)

---

## ⚡ Quick Start

### 1. Clone Repository or Download Model
```bash
# Method 1: Download from Hugging Face
hf download LiquidAI/LFM2-350M --local-dir LFM2-350M

# Method 2: Git clone
git clone https://huggingface.co/LiquidAI/LFM2-350M
```

### 2. Install Dependencies
```bash
pip install torch transformers gradio accelerate
```

### 3. Run Interface
```bash
python gradio_chat.py
```

### 4. Access Interface
Open browser and visit: http://localhost:7860

---

## 🔧 Detailed Installation

### Step 1: Setup Python Environment

#### Option A: Using Conda (Recommended)
```bash
# Create new environment
conda create -n lfm2-chat python=3.10
conda activate lfm2-chat

# Install PyTorch (CPU version)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# Install PyTorch (GPU version - CUDA 11.8)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

#### Option B: Using Virtual Environment
```bash
# Create virtual environment
python -m venv lfm2-env

# Activate environment (Windows)
lfm2-env\Scripts\activate

# Activate environment (Linux/macOS)
source lfm2-env/bin/activate
```

### Step 2: Install Dependencies
```bash
# Core dependencies
pip install transformers>=4.55.0
pip install gradio>=4.0.0
pip install torch>=2.0.0

# Optional acceleration packages
pip install accelerate  # Multi-GPU support
pip install flash-attn  # Flash Attention (requires GPU)
```

### Step 3: Download Model
```bash
# Install Hugging Face CLI
pip install huggingface_hub

# Download model
huggingface-cli download LiquidAI/LFM2-350M --local-dir ./
```

### Step 4: Verify Installation
```bash
python -c "import torch; print('PyTorch:', torch.__version__)"
python -c "import transformers; print('Transformers:', transformers.__version__)"
python -c "import gradio; print('Gradio:', gradio.__version__)"
```

---

## ⚙️ Configuration Options

### Environment Variables
```bash
# Set device (optional)
export CUDA_VISIBLE_DEVICES=0  # Use first GPU
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True  # Memory optimization
```

### Model Configuration
Modify in `gradio_chat.py`:

```python
# Device configuration
device_map = "auto"        # Auto device allocation
# device_map = "cpu"       # Force CPU usage
# device_map = "cuda:0"    # Use specific GPU

# Precision configuration
torch_dtype = torch.bfloat16  # Recommended
# torch_dtype = torch.float16  # More memory efficient
# torch_dtype = torch.float32  # Higher precision

# Attention mechanism (requires compatible GPU)
# attn_implementation = "flash_attention_2"
```

### Network Configuration
```python
# Modify in demo.launch() in gradio_chat.py
demo.launch(
    server_name="0.0.0.0",    # Allow external access
    server_port=7860,         # Port number
    share=True,               # Create public link
    auth=("admin", "pass123") # Add authentication (optional)
)
```

---

## 🛠️ Troubleshooting

### Common Issues

#### Issue 1: Model Loading Failed
```
Error: OSError: [Errno 2] No such file or directory
```
**Solution**:
```bash
# Ensure model files exist
ls -la *.safetensors config.json tokenizer.json

# Re-download model
hf download LiquidAI/LFM2-350M --local-dir ./
```

#### Issue 2: Out of Memory
```
Error: RuntimeError: CUDA out of memory
```
**Solution**:
```python
# Method 1: Lower precision
torch_dtype = torch.float16  # Replace bfloat16

# Method 2: Use CPU
device_map = "cpu"

# Method 3: Reduce max_tokens
max_tokens = 256  # Reduce from 512
```

#### Issue 3: Gradio Launch Failed
```
Error: ImportError: No module named 'gradio'
```
**Solution**:
```bash
# Upgrade pip
pip install --upgrade pip

# Reinstall gradio
pip install gradio>=4.0.0

# Check version conflicts
pip list | grep gradio
```

---

## 🚀 Performance Optimization

### 1. Model Quantization (Optional)
```python
# 8-bit quantization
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

### 2. Compilation Optimization (PyTorch 2.0+)
```python
# Compile model for better performance
model = torch.compile(model)
```

### 3. Cache Optimization
```python
# Enable KV cache
model.config.use_cache = True

# Pre-allocate cache
model.generation_config.cache_implementation = "static"
```

---

## 🌐 Production Deployment

### Docker Deployment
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
# Build and run
docker build -t lfm2-chat .
docker run -p 7860:7860 lfm2-chat
```

### Nginx Reverse Proxy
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

### Process Management (Systemd)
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

## 📞 Getting Help

- **Official Docs**: https://huggingface.co/LiquidAI/LFM2-350M
- **Gradio Docs**: https://gradio.app/docs/
- **Issue Reports**: Create GitHub Issue
- **Community**: Hugging Face Forums

---

✨ **Happy Chatting!**

