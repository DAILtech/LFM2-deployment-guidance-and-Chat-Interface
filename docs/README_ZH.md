# 🤖 LFM2-350M 交互式聊天界面

[English](README_EN.md) | **中文** | [日本語](README_JA.md) | [한국어](README_KO.md) | [Français](README_FR.md) | [Español](README_ES.md)

![LFM2-350M](https://img.shields.io/badge/模型-LFM2--350M-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![Gradio](https://img.shields.io/badge/界面-Gradio-orange)
![License](https://img.shields.io/badge/许可证-LFM--1.0-red)

---

## 🌟 特色功能

- **🚀 超快推理** - 训练速度提升3倍，CPU解码速度比Qwen3快2倍
- **🌍 多语言支持** - 支持8种语言：中文、英文、日文、韩文、法文、德文、阿拉伯文、西班牙文
- **💡 智能对话** - 完美适用于创意写作、数据提取、RAG任务
- **⚡ 边缘优化** - 在CPU/GPU/NPU上高效运行，适合手机、笔记本、车载部署
- **🎨 精美界面** - 现代化Gradio网页界面，实时参数调节
- **🔧 简易设置** - 一键安装和部署

---

## 📸 界面截图

### 主要聊天界面
![聊天界面](https://via.placeholder.com/800x400/1e3a8a/ffffff?text=LFM2-350M+聊天界面)

### 参数控制面板
![参数面板](https://via.placeholder.com/400x600/059669/ffffff?text=实时参数调节)

---

## 🚀 快速开始

### 1. 下载模型
```bash
# 使用Hugging Face CLI（推荐）
hf download LiquidAI/LFM2-350M --local-dir LFM2-350M
cd LFM2-350M

# 或使用git克隆
git clone https://huggingface.co/LiquidAI/LFM2-350M
cd LFM2-350M
```

### 2. 安装依赖
```bash
pip install torch transformers gradio accelerate
```

### 3. 运行界面
```bash
python gradio_chat.py
```

### 4. 访问界面
打开浏览器：**http://localhost:7860**

---

## 💬 使用示例

### 基础对话
```
用户：什么是人工智能？
助手：人工智能（AI）是计算机科学的一个分支，旨在创造能够执行通常需要人类智能才能完成的任务的机器...
```

### 创意写作
```
用户：写一首关于春天的短诗
助手：春风轻拂面，
樱花满枝头，
万物复苏时，
生机遍大地。
```

### 多语言交流
```
用户：What is quantum computing?
助手：Quantum computing is a type of computation that harnesses quantum mechanics...

用户：¿Qué es el aprendizaje automático?
助手：El aprendizaje automático es una rama de la inteligencia artificial...
```

---

## 🛠️ 界面功能

### 🎯 实时参数调节
- **Temperature** (0.1-2.0) - 控制创造性
- **Max Tokens** (50-1000) - 回复长度
- **Min P** (0.01-0.5) - 输出精确度
- **Repetition Penalty** (1.0-1.5) - 避免重复
- **System Prompt** - 自定义AI行为

### 🔄 交互控制
- **清除历史** - 重置对话
- **重载模型** - 刷新模型状态
- **示例问题** - 快速开始模板
- **参数预设** - 优化设置

### 📱 响应式设计
- 现代化聊天气泡
- 实时打字指示器
- 移动端友好界面
- 深色/浅色主题支持

---

## 📊 模型信息

| 属性 | 值 |
|------|-----|
| **模型名称** | LiquidAI LFM2-350M |
| **参数量** | 354M |
| **架构** | 16层（10个卷积层 + 6个注意力层） |
| **上下文长度** | 32,768 tokens |
| **词汇表** | 65,536 tokens |
| **精度** | bfloat16 |
| **支持语言** | 中、英、日、韩、法、德、阿、西 |

---

## 🎯 使用场景

### 💼 商业应用
- **客户支持** - 自动化问答系统
- **内容创作** - 营销文案、博客、社媒内容
- **数据分析** - 从文档中提取见解
- **翻译服务** - 多语言沟通

### 🎓 教育用途
- **辅导教学** - 个性化学习辅助
- **语言学习** - 练习对话
- **研究助手** - 信息综合
- **创意写作** - 故事和诗歌创作

### 🔬 开发与研究
- **RAG系统** - 检索增强生成
- **聊天机器人** - 对话AI开发
- **边缘部署** - 移动和物联网应用
- **微调训练** - 自定义领域适应

---

## 📋 系统要求

### 最低要求
- **操作系统**：Windows 10+、Linux、macOS
- **Python**：3.8+
- **内存**：4GB
- **存储空间**：2GB可用空间

### 推荐配置
- **内存**：8GB+以获得更好性能
- **显卡**：NVIDIA GPU用于更快推理
- **存储**：SSD用于更快加载

---

## 🔧 配置说明

### 环境变量
```bash
# GPU配置
export CUDA_VISIBLE_DEVICES=0

# 内存优化
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
```

### 模型设置
```python
# 精度选项
torch_dtype = torch.bfloat16  # 推荐
torch_dtype = torch.float16   # 内存高效
torch_dtype = torch.float32   # 高精度

# 设备选项
device_map = "auto"    # 自动分配
device_map = "cpu"     # 仅CPU
device_map = "cuda:0"  # 特定GPU
```

---

## 📚 文档资源

- **[部署指南](DEPLOYMENT.md)** - 完整安装说明
- **[问题解决](DEPLOYMENT.md#故障排除)** - 常见问题和解决方案
- **[性能优化](DEPLOYMENT.md#性能优化)** - 优化指南
- **[生产部署](DEPLOYMENT.md#生产环境部署)** - 生产环境配置

---

## 🤝 贡献指南

欢迎贡献！您可以通过以下方式帮助：

1. **🐛 报告错误** - 提交详细的问题报告
2. **✨ 建议功能** - 提出新功能想法
3. **📖 改进文档** - 增强文档质量
4. **🔧 提交PR** - 代码改进和修复

### 开发环境设置
```bash
# 克隆仓库
git clone <你的fork>
cd LFM2-350M

# 安装开发依赖
pip install -e .[dev]

# 运行测试
pytest tests/

# 格式化代码
black gradio_chat.py
```

---

## 📄 许可证

本项目采用 **LFM开放许可证v1.0**。详见[LICENSE](LICENSE)文件。

---

## 🙏 致谢

- **[Liquid AI](https://www.liquid.ai/)** - 提供出色的LFM2-350M模型
- **[Hugging Face](https://huggingface.co/)** - 提供transformers库和模型托管
- **[Gradio](https://gradio.app/)** - 提供美观的网页界面框架
- **社区贡献者** - 提供测试和反馈

---

## 📞 技术支持

- **🌐 官方网站**：https://www.liquid.ai/
- **📖 模型卡片**：https://huggingface.co/LiquidAI/LFM2-350M
- **💬 社区讨论**：Hugging Face讨论区
- **🐛 问题报告**：GitHub Issues

---

## ⭐ Star历史

如果觉得这个项目有帮助，请考虑给我们一个star！

[![Star History Chart](https://api.star-history.com/svg?repos=your-username/lfm2-chat&type=Date)](https://star-history.com/#your-username/lfm2-chat&Date)

---

**用❤️为AI社区而制作**

*体验LFM2-350M边缘AI的强大力量！*

