# 🚀 LFM2-350M Chat Interface 部署教程

## 📋 目录
- [系统要求](#系统要求)
- [快速开始](#快速开始)
- [详细安装步骤](#详细安装步骤)
- [配置选项](#配置选项)
- [故障排除](#故障排除)
- [性能优化](#性能优化)
- [生产环境部署](#生产环境部署)

---

## 🖥️ 系统要求

### 最低要求
- **操作系统**: Windows 10+, Linux, macOS
- **Python**: 3.8+
- **内存**: 4GB RAM
- **硬盘**: 2GB 可用空间
- **网络**: 用于下载模型文件

### 推荐配置
- **内存**: 8GB+ RAM
- **GPU**: NVIDIA GPU (可选，加速推理)
- **硬盘**: SSD (更快的模型加载)

---

## ⚡ 快速开始

### 1. 克隆仓库或下载模型
```bash
# 方法1: 从Hugging Face下载
hf download LiquidAI/LFM2-350M --local-dir LFM2-350M

# 方法2: Git克隆
git clone https://huggingface.co/LiquidAI/LFM2-350M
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
打开浏览器访问: http://localhost:7860

---

## 🔧 详细安装步骤

### Step 1: 准备Python环境

#### 方式A: 使用Conda (推荐)
```bash
# 创建新环境
conda create -n lfm2-chat python=3.10
conda activate lfm2-chat

# 安装PyTorch (CPU版本)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# 安装PyTorch (GPU版本 - CUDA 11.8)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

#### 方式B: 使用虚拟环境
```bash
# 创建虚拟环境
python -m venv lfm2-env

# 激活环境 (Windows)
lfm2-env\Scripts\activate

# 激活环境 (Linux/macOS)
source lfm2-env/bin/activate
```

### Step 2: 安装依赖包
```bash
# 核心依赖
pip install transformers>=4.55.0
pip install gradio>=4.0.0
pip install torch>=2.0.0

# 可选加速包
pip install accelerate  # 多GPU支持
pip install flash-attn  # Flash Attention (需要GPU)
```

### Step 3: 下载模型
```bash
# 安装Hugging Face CLI
pip install huggingface_hub

# 下载模型
huggingface-cli download LiquidAI/LFM2-350M --local-dir ./
```

### Step 4: 验证安装
```bash
python -c "import torch; print('PyTorch:', torch.__version__)"
python -c "import transformers; print('Transformers:', transformers.__version__)"
python -c "import gradio; print('Gradio:', gradio.__version__)"
```

---

## ⚙️ 配置选项

### 环境变量
```bash
# 设置设备 (可选)
export CUDA_VISIBLE_DEVICES=0  # 使用第一个GPU
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True  # 内存优化
```

### 模型配置
在 `gradio_chat.py` 中修改：

```python
# 设备配置
device_map = "auto"        # 自动分配设备
# device_map = "cpu"       # 强制使用CPU
# device_map = "cuda:0"    # 使用特定GPU

# 精度配置
torch_dtype = torch.bfloat16  # 推荐
# torch_dtype = torch.float16  # 更省内存
# torch_dtype = torch.float32  # 更高精度

# 注意力机制 (需要兼容GPU)
# attn_implementation = "flash_attention_2"
```

### 网络配置
```python
# 在gradio_chat.py的demo.launch()中修改
demo.launch(
    server_name="0.0.0.0",    # 允许外部访问
    server_port=7860,         # 端口号
    share=True,               # 创建公共链接
    auth=("admin", "pass123") # 添加认证 (可选)
)
```

---

## 🛠️ 故障排除

### 常见问题

#### 问题1: 模型加载失败
```
错误: OSError: [Errno 2] No such file or directory
```
**解决方案**:
```bash
# 确保模型文件存在
ls -la *.safetensors config.json tokenizer.json

# 重新下载模型
hf download LiquidAI/LFM2-350M --local-dir ./
```

#### 问题2: 内存不足
```
错误: RuntimeError: CUDA out of memory
```
**解决方案**:
```python
# 方法1: 降低精度
torch_dtype = torch.float16  # 替换 bfloat16

# 方法2: 使用CPU
device_map = "cpu"

# 方法3: 减少max_tokens
max_tokens = 256  # 从512降低
```

#### 问题3: Gradio启动失败
```
错误: ImportError: No module named 'gradio'
```
**解决方案**:
```bash
# 升级pip
pip install --upgrade pip

# 重新安装gradio
pip install gradio>=4.0.0

# 检查版本冲突
pip list | grep gradio
```

#### 问题4: 生成结果异常
```
警告: The attention mask is not set
```
**解决方案**: 这是正常警告，不影响使用。如需消除：
```python
# 在generate()中添加
attention_mask = torch.ones_like(input_ids)
output = model.generate(
    input_ids,
    attention_mask=attention_mask,
    # ... 其他参数
)
```

### 性能问题

#### CPU推理过慢
```bash
# 使用优化的BLAS库
pip install mkl

# 设置线程数
export OMP_NUM_THREADS=4
export MKL_NUM_THREADS=4
```

#### GPU推理问题
```python
# 检查GPU可用性
import torch
print(torch.cuda.is_available())
print(torch.cuda.device_count())

# 清理GPU缓存
torch.cuda.empty_cache()
```

---

## 🚀 性能优化

### 1. 模型量化 (可选)
```python
# 8-bit量化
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

### 2. 编译优化 (PyTorch 2.0+)
```python
# 编译模型以获得更好性能
model = torch.compile(model)
```

### 3. 缓存优化
```python
# 启用KV缓存
model.config.use_cache = True

# 预分配缓存
model.generation_config.cache_implementation = "static"
```

---

## 🌐 生产环境部署

### 使用Docker部署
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
# 构建和运行
docker build -t lfm2-chat .
docker run -p 7860:7860 lfm2-chat
```

### 使用nginx反向代理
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

### 进程管理 (Systemd)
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

```bash
# 启用服务
sudo systemctl enable lfm2-chat
sudo systemctl start lfm2-chat
sudo systemctl status lfm2-chat
```

---

## 📊 监控和日志

### 添加日志记录
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('chat.log'),
        logging.StreamHandler()
    ]
)
```

### 资源监控
```bash
# CPU和内存使用
htop

# GPU使用 (如果有)
nvidia-smi

# 磁盘使用
df -h
```

---

## 📝 更新和维护

### 定期更新
```bash
# 更新依赖
pip install --upgrade transformers gradio torch

# 检查新版本模型
huggingface-cli repo info LiquidAI/LFM2-350M
```

### 备份和恢复
```bash
# 备份配置
tar -czf lfm2-backup.tar.gz *.py *.md config/

# 恢复配置
tar -xzf lfm2-backup.tar.gz
```

---

## 📞 获取帮助

- **官方文档**: https://huggingface.co/LiquidAI/LFM2-350M
- **Gradio文档**: https://gradio.app/docs/
- **问题报告**: 创建GitHub Issue
- **社区讨论**: Hugging Face论坛

---

✨ **祝您使用愉快！**