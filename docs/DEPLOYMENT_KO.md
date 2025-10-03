# 🚀 LFM2-350M 채팅 인터페이스 배포 가이드

[中文版本](DEPLOYMENT.md) | [English](DEPLOYMENT_EN.md) | [日本語](DEPLOYMENT_JA.md) | **한국어** | [Français](DEPLOYMENT_FR.md) | [Español](DEPLOYMENT_ES.md)

---

## 📋 목차
- [시스템 요구사항](#시스템-요구사항)
- [빠른 시작](#빠른-시작)
- [상세 설치](#상세-설치)
- [설정 옵션](#설정-옵션)
- [문제 해결](#문제-해결)
- [성능 최적화](#성능-최적화)
- [프로덕션 배포](#프로덕션-배포)

---

## 🖥️ 시스템 요구사항

### 최소 요구사항
- **OS**: Windows 10+, Linux, macOS
- **Python**: 3.8+
- **메모리**: 4GB RAM
- **저장공간**: 2GB 여유 공간
- **네트워크**: 모델 파일 다운로드용

### 권장 구성
- **메모리**: 8GB+ RAM
- **GPU**: NVIDIA GPU (선택사항, 빠른 추론용)
- **저장공간**: SSD (빠른 모델 로딩용)

---

## ⚡ 빠른 시작

### 1. 리포지토리 복제 또는 모델 다운로드
```bash
# 방법 1: Hugging Face에서 다운로드
hf download LiquidAI/LFM2-350M --local-dir LFM2-350M

# 방법 2: Git 복제
git clone https://huggingface.co/LiquidAI/LFM2-350M
```

### 2. 종속성 설치
```bash
pip install torch transformers gradio accelerate
```

### 3. 인터페이스 실행
```bash
python gradio_chat.py
```

### 4. 인터페이스 접속
브라우저를 열고 http://localhost:7860 방문

---

## 🔧 상세 설치

### 단계 1: Python 환경 설정

#### 옵션 A: Conda 사용 (권장)
```bash
# 새 환경 생성
conda create -n lfm2-chat python=3.10
conda activate lfm2-chat

# PyTorch 설치 (CPU 버전)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# PyTorch 설치 (GPU 버전 - CUDA 11.8)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

#### 옵션 B: 가상환경 사용
```bash
# 가상환경 생성
python -m venv lfm2-env

# 환경 활성화 (Windows)
lfm2-env\Scripts\activate

# 환경 활성화 (Linux/macOS)
source lfm2-env/bin/activate
```

### 단계 2: 종속성 설치
```bash
# 핵심 종속성
pip install transformers>=4.55.0
pip install gradio>=4.0.0
pip install torch>=2.0.0

# 선택적 가속 패키지
pip install accelerate  # 멀티GPU 지원
pip install flash-attn  # Flash Attention (GPU 필요)
```

### 단계 3: 모델 다운로드
```bash
# Hugging Face CLI 설치
pip install huggingface_hub

# 모델 다운로드
huggingface-cli download LiquidAI/LFM2-350M --local-dir ./
```

### 단계 4: 설치 확인
```bash
python -c "import torch; print('PyTorch:', torch.__version__)"
python -c "import transformers; print('Transformers:', transformers.__version__)"
python -c "import gradio; print('Gradio:', gradio.__version__)"
```

---

## ⚙️ 설정 옵션

### 환경 변수
```bash
# 디바이스 설정 (선택사항)
export CUDA_VISIBLE_DEVICES=0  # 첫 번째 GPU 사용
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True  # 메모리 최적화
```

### 모델 설정
`gradio_chat.py`에서 수정:

```python
# 디바이스 설정
device_map = "auto"        # 자동 디바이스 할당
# device_map = "cpu"       # CPU 사용 강제
# device_map = "cuda:0"    # 특정 GPU 사용

# 정밀도 설정
torch_dtype = torch.bfloat16  # 권장
# torch_dtype = torch.float16  # 메모리 절약
# torch_dtype = torch.float32  # 높은 정밀도

# 어텐션 메커니즘 (호환 GPU 필요)
# attn_implementation = "flash_attention_2"
```

### 네트워크 설정
```python
# gradio_chat.py의 demo.launch()에서 수정
demo.launch(
    server_name="0.0.0.0",    # 외부 접근 허용
    server_port=7860,         # 포트 번호
    share=True,               # 공개 링크 생성
    auth=("admin", "pass123") # 인증 추가 (선택사항)
)
```

---

## 🛠️ 문제 해결

### 일반적인 문제

#### 문제 1: 모델 로딩 실패
```
오류: OSError: [Errno 2] No such file or directory
```
**해결책**:
```bash
# 모델 파일 존재 확인
ls -la *.safetensors config.json tokenizer.json

# 모델 재다운로드
hf download LiquidAI/LFM2-350M --local-dir ./
```

#### 문제 2: 메모리 부족
```
오류: RuntimeError: CUDA out of memory
```
**해결책**:
```python
# 방법 1: 정밀도 낮추기
torch_dtype = torch.float16  # bfloat16에서 변경

# 방법 2: CPU 사용
device_map = "cpu"

# 방법 3: max_tokens 줄이기
max_tokens = 256  # 512에서 감소
```

#### 문제 3: Gradio 시작 실패
```
오류: ImportError: No module named 'gradio'
```
**해결책**:
```bash
# pip 업그레이드
pip install --upgrade pip

# gradio 재설치
pip install gradio>=4.0.0

# 버전 충돌 확인
pip list | grep gradio
```

---

## 🚀 성능 최적화

### 1. 모델 양자화 (선택사항)
```python
# 8비트 양자화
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

### 2. 컴파일 최적화 (PyTorch 2.0+)
```python
# 더 나은 성능을 위한 모델 컴파일
model = torch.compile(model)
```

### 3. 캐시 최적화
```python
# KV 캐시 활성화
model.config.use_cache = True

# 캐시 사전 할당
model.generation_config.cache_implementation = "static"
```

---

## 🌐 프로덕션 배포

### Docker 배포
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
# 빌드 및 실행
docker build -t lfm2-chat .
docker run -p 7860:7860 lfm2-chat
```

### Nginx 리버스 프록시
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

### 프로세스 관리 (Systemd)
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

## 📞 도움 받기

- **공식 문서**: https://huggingface.co/LiquidAI/LFM2-350M
- **Gradio 문서**: https://gradio.app/docs/
- **이슈 보고**: GitHub Issue 생성
- **커뮤니티**: Hugging Face 포럼

---

✨ **즐거운 채팅!**

