# 🤖 LFM2-350M Interactive Chat Interface

**English** | [中文](README_ZH.md) | [日本語](README_JA.md) | [한국어](README_KO.md) | [Français](README_FR.md) | [Español](README_ES.md)

![LFM2-350M](https://img.shields.io/badge/Model-LFM2--350M-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![Gradio](https://img.shields.io/badge/Interface-Gradio-orange)
![License](https://img.shields.io/badge/License-LFM--1.0-red)

---

## 🌟 Features

- **🚀 Fast Inference** - 3x faster training, 2x faster decode on CPU vs Qwen3
- **🌍 Multilingual** - Supports 8 languages: EN, ZH, JA, KO, FR, DE, AR, ES
- **💡 Smart Chat** - Perfect for creative writing, data extraction, RAG tasks
- **⚡ Edge Optimized** - Efficient on CPU/GPU/NPU for mobile, laptop, vehicle deployment
- **🎨 Beautiful UI** - Modern Gradio web interface with real-time parameters
- **🔧 Easy Setup** - One-click installation and deployment

---

## 📸 Screenshots

### Main Chat Interface
![Chat Interface](https://via.placeholder.com/800x400/1e3a8a/ffffff?text=LFM2-350M+Chat+Interface)

### Parameter Controls
![Parameters](https://via.placeholder.com/400x600/059669/ffffff?text=Real-time+Parameters)

---

## 🚀 Quick Start

### 1. Download Model
```bash
# Using Hugging Face CLI (recommended)
hf download LiquidAI/LFM2-350M --local-dir LFM2-350M
cd LFM2-350M

# Or clone with git
git clone https://huggingface.co/LiquidAI/LFM2-350M
cd LFM2-350M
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
Open browser: **http://localhost:7860**

---

## 💬 Usage Examples

### Basic Conversation
```
User: What is artificial intelligence?
Assistant: Artificial intelligence (AI) is a branch of computer science that aims to create machines capable of performing tasks that typically require human intelligence...
```

### Creative Writing
```
User: Write a short poem about spring
Assistant: Cherry blossoms dance,
Gentle breeze through emerald leaves,
Life awakens fresh.
```

### Multilingual Support
```
User: 请介绍一下量子计算
Assistant: 量子计算是一种基于量子力学原理的计算方式...

User: ¿Qué es el machine learning?
Assistant: El machine learning es una rama de la inteligencia artificial...
```

---

## 🛠️ Interface Features

### 🎯 Real-time Parameters
- **Temperature** (0.1-2.0) - Control creativity
- **Max Tokens** (50-1000) - Response length
- **Min P** (0.01-0.5) - Output precision
- **Repetition Penalty** (1.0-1.5) - Avoid repetition
- **System Prompt** - Customize AI behavior

### 🔄 Interactive Controls
- **Clear History** - Reset conversation
- **Reload Model** - Refresh model state
- **Example Questions** - Quick start templates
- **Parameter Presets** - Optimized settings

### 📱 Responsive Design
- Modern chat bubbles
- Real-time typing indicators
- Mobile-friendly interface
- Dark/light theme support

---

## 📊 Model Information

| Property | Value |
|----------|--------|
| **Model Name** | LiquidAI LFM2-350M |
| **Parameters** | 354M |
| **Architecture** | 16 layers (10 conv + 6 attention) |
| **Context Length** | 32,768 tokens |
| **Vocabulary** | 65,536 tokens |
| **Precision** | bfloat16 |
| **Languages** | EN, ZH, JA, KO, FR, DE, AR, ES |

---

## 🎯 Use Cases

### 💼 Business Applications
- **Customer Support** - Automated Q&A systems
- **Content Creation** - Marketing copy, blogs, social media
- **Data Analysis** - Extract insights from documents
- **Translation** - Multi-language communication

### 🎓 Educational Use
- **Tutoring** - Personalized learning assistance
- **Language Learning** - Practice conversations
- **Research** - Information synthesis
- **Creative Writing** - Story and poem generation

### 🔬 Development & Research
- **RAG Systems** - Retrieval-augmented generation
- **Chatbots** - Conversational AI development
- **Edge Deployment** - Mobile and IoT applications
- **Fine-tuning** - Custom domain adaptation

---

## 📋 System Requirements

### Minimum Requirements
- **OS**: Windows 10+, Linux, macOS
- **Python**: 3.8+
- **RAM**: 4GB
- **Storage**: 2GB available space

### Recommended
- **RAM**: 8GB+ for better performance
- **GPU**: NVIDIA GPU for faster inference
- **Storage**: SSD for faster loading

---

## 🔧 Configuration

### Environment Variables
```bash
# GPU Configuration
export CUDA_VISIBLE_DEVICES=0

# Memory Optimization
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
```

### Model Settings
```python
# Precision options
torch_dtype = torch.bfloat16  # Recommended
torch_dtype = torch.float16   # Memory efficient
torch_dtype = torch.float32   # High precision

# Device options
device_map = "auto"    # Auto allocation
device_map = "cpu"     # CPU only
device_map = "cuda:0"  # Specific GPU
```

---

## 📚 Documentation

- **[Deployment Guide](DEPLOYMENT_EN.md)** - Complete setup instructions
- **[Troubleshooting](DEPLOYMENT_EN.md#troubleshooting)** - Common issues and solutions
- **[Performance Tips](DEPLOYMENT_EN.md#performance-optimization)** - Optimization guide
- **[Production Deploy](DEPLOYMENT_EN.md#production-deployment)** - Production setup

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **🐛 Report Bugs** - Submit detailed issue reports
2. **✨ Suggest Features** - Propose new functionality
3. **📖 Improve Docs** - Enhance documentation
4. **🔧 Submit PRs** - Code improvements and fixes

### Development Setup
```bash
# Clone repository
git clone <your-fork>
cd LFM2-350M

# Install dev dependencies
pip install -e .[dev]

# Run tests
pytest tests/

# Format code
black gradio_chat.py
```

---

## 📄 License

This project is licensed under the **LFM Open License v1.0**. See [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgments

- **[Liquid AI](https://www.liquid.ai/)** - For the amazing LFM2-350M model
- **[Hugging Face](https://huggingface.co/)** - For the transformers library and model hosting
- **[Gradio](https://gradio.app/)** - For the beautiful web interface framework
- **Community Contributors** - For testing and feedback

---

## 📞 Support

- **🌐 Official Website**: https://www.liquid.ai/
- **📖 Model Card**: https://huggingface.co/LiquidAI/LFM2-350M
- **💬 Community**: Hugging Face Discussions
- **🐛 Issues**: GitHub Issues

---

## ⭐ Star History

If you find this project helpful, please consider giving it a star!

[![Star History Chart](https://api.star-history.com/svg?repos=your-username/lfm2-chat&type=Date)](https://star-history.com/#your-username/lfm2-chat&Date)

---

**Made with ❤️ for the AI Community**

*Experience the power of edge AI with LFM2-350M!*

