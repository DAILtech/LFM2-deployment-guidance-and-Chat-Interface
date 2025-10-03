# 🤖 LFM2-350M 인터랙티브 채팅 인터페이스

[English](README_EN.md) | [中文](README_ZH.md) | [日本語](README_JA.md) | **한국어** | [Français](README_FR.md) | [Español](README_ES.md)

![LFM2-350M](https://img.shields.io/badge/모델-LFM2--350M-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![Gradio](https://img.shields.io/badge/인터페이스-Gradio-orange)
![License](https://img.shields.io/badge/라이센스-LFM--1.0-red)

---

## 🌟 주요 기능

- **🚀 빠른 추론** - 3배 빠른 훈련, Qwen3 대비 CPU에서 2배 빠른 디코딩
- **🌍 다국어 지원** - 8개 언어 지원: 한국어, 영어, 중국어, 일본어, 프랑스어, 독일어, 아랍어, 스페인어
- **💡 스마트 채팅** - 창의적 글쓰기, 데이터 추출, RAG 작업에 완벽
- **⚡ 엣지 최적화** - CPU/GPU/NPU에서 효율적 실행, 모바일, 노트북, 차량 배포 지원
- **🎨 아름다운 UI** - 모던한 Gradio 웹 인터페이스, 실시간 매개변수 조정
- **🔧 간편 설치** - 원클릭 설치 및 배포

---

## 📸 스크린샷

### 메인 채팅 인터페이스
![채팅 인터페이스](https://via.placeholder.com/800x400/1e3a8a/ffffff?text=LFM2-350M+채팅+인터페이스)

### 매개변수 컨트롤
![매개변수](https://via.placeholder.com/400x600/059669/ffffff?text=실시간+매개변수)

---

## 🚀 빠른 시작

### 1. 모델 다운로드
```bash
# Hugging Face CLI 사용 (권장)
hf download LiquidAI/LFM2-350M --local-dir LFM2-350M
cd LFM2-350M

# 또는 git으로 클론
git clone https://huggingface.co/LiquidAI/LFM2-350M
cd LFM2-350M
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
브라우저 열기: **http://localhost:7860**

---

## 💬 사용 예시

### 기본 대화
```
사용자: 인공지능이 무엇인가요?
어시스턴트: 인공지능(AI)은 일반적으로 인간의 지능이 필요한 작업을 수행할 수 있는 기계를 만드는 것을 목표로 하는 컴퓨터 과학의 한 분야입니다...
```

### 창의적 글쓰기
```
사용자: 봄에 관한 짧은 시를 써주세요
어시스턴트: 벚꽃이 피어나고,
따뜻한 바람이 불어와,
새로운 생명이 깨어나며,
희망찬 봄이 다가온다.
```

### 다국어 지원
```
사용자: What is machine learning?
어시스턴트: Machine learning is a subset of artificial intelligence that enables computers to learn...

사용자: 机器学习是什么？
어시스턴트: 机器学习是人工智能的一个子领域，它使计算机能够从数据中学习...
```

---

## 🛠️ 인터페이스 기능

### 🎯 실시간 매개변수
- **Temperature** (0.1-2.0) - 창의성 제어
- **Max Tokens** (50-1000) - 응답 길이
- **Min P** (0.01-0.5) - 출력 정확도
- **Repetition Penalty** (1.0-1.5) - 반복 방지
- **System Prompt** - AI 동작 커스터마이징

### 🔄 인터랙티브 컨트롤
- **히스토리 지우기** - 대화 초기화
- **모델 재로드** - 모델 상태 새로고침
- **예시 질문** - 빠른 시작 템플릿
- **매개변수 프리셋** - 최적화된 설정

### 📱 반응형 디자인
- 모던한 채팅 버블
- 실시간 타이핑 인디케이터
- 모바일 친화적 인터페이스
- 다크/라이트 테마 지원

---

## 📊 모델 정보

| 속성 | 값 |
|------|-----|
| **모델명** | LiquidAI LFM2-350M |
| **매개변수** | 354M |
| **아키텍처** | 16층 (10 컨볼루션 + 6 어텐션) |
| **컨텍스트 길이** | 32,768 토큰 |
| **어휘** | 65,536 토큰 |
| **정밀도** | bfloat16 |
| **지원 언어** | 한, 영, 중, 일, 프, 독, 아, 서 |

---

## 🎯 사용 사례

### 💼 비즈니스 애플리케이션
- **고객 지원** - 자동화된 Q&A 시스템
- **콘텐츠 생성** - 마케팅 카피, 블로그, 소셜 미디어
- **데이터 분석** - 문서에서 인사이트 추출
- **번역** - 다국어 커뮤니케이션

### 🎓 교육 활용
- **튜터링** - 개인화된 학습 지원
- **언어 학습** - 대화 연습
- **연구** - 정보 종합
- **창의적 글쓰기** - 스토리 및 시 생성

### 🔬 개발 & 연구
- **RAG 시스템** - 검색 증강 생성
- **챗봇** - 대화형 AI 개발
- **엣지 배포** - 모바일 및 IoT 애플리케이션
- **파인튜닝** - 커스텀 도메인 적응

---

## 📋 시스템 요구사항

### 최소 요구사항
- **OS**: Windows 10+, Linux, macOS
- **Python**: 3.8+
- **RAM**: 4GB
- **저장공간**: 2GB 여유 공간

### 권장사항
- **RAM**: 더 나은 성능을 위해 8GB+
- **GPU**: 빠른 추론을 위한 NVIDIA GPU
- **저장공간**: 빠른 로딩을 위한 SSD

---

## 🔧 구성

### 환경 변수
```bash
# GPU 구성
export CUDA_VISIBLE_DEVICES=0

# 메모리 최적화
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
```

### 모델 설정
```python
# 정밀도 옵션
torch_dtype = torch.bfloat16  # 권장
torch_dtype = torch.float16   # 메모리 효율적
torch_dtype = torch.float32   # 고정밀도

# 디바이스 옵션
device_map = "auto"    # 자동 할당
device_map = "cpu"     # CPU만
device_map = "cuda:0"  # 특정 GPU
```

---

## 📚 문서

- **[배포 가이드](DEPLOYMENT_KO.md)** - 완전한 설정 지침
- **[문제 해결](DEPLOYMENT_KO.md#문제-해결)** - 일반적인 문제와 해결책
- **[성능 팁](DEPLOYMENT_KO.md#성능-최적화)** - 최적화 가이드
- **[프로덕션 배포](DEPLOYMENT_KO.md#프로덕션-배포)** - 프로덕션 설정

---

## 🤝 기여

기여를 환영합니다! 도움을 주는 방법:

1. **🐛 버그 리포트** - 상세한 이슈 리포트 제출
2. **✨ 기능 제안** - 새로운 기능 제안
3. **📖 문서 개선** - 문서 품질 향상
4. **🔧 풀 리퀘스트** - 코드 개선 및 수정

### 개발 환경 설정
```bash
# 리포지토리 클론
git clone <your-fork>
cd LFM2-350M

# 개발 종속성 설치
pip install -e .[dev]

# 테스트 실행
pytest tests/

# 코드 포맷
black gradio_chat.py
```

---

## 📄 라이센스

이 프로젝트는 **LFM 오픈 라이센스 v1.0** 하에 라이센스됩니다. 자세한 내용은 [LICENSE](LICENSE)를 참조하세요.

---

## 🙏 감사의 말

- **[Liquid AI](https://www.liquid.ai/)** - 놀라운 LFM2-350M 모델 제공
- **[Hugging Face](https://huggingface.co/)** - transformers 라이브러리 및 모델 호스팅
- **[Gradio](https://gradio.app/)** - 아름다운 웹 인터페이스 프레임워크
- **커뮤니티 기여자** - 테스트 및 피드백

---

## 📞 지원

- **🌐 공식 웹사이트**: https://www.liquid.ai/
- **📖 모델 카드**: https://huggingface.co/LiquidAI/LFM2-350M
- **💬 커뮤니티**: Hugging Face 토론
- **🐛 이슈**: GitHub Issues

---

## ⭐ Star 히스토리

이 프로젝트가 도움이 되었다면 star를 주는 것을 고려해주세요!

[![Star History Chart](https://api.star-history.com/svg?repos=your-username/lfm2-chat&type=Date)](https://star-history.com/#your-username/lfm2-chat&Date)

---

**AI 커뮤니티를 위해 ❤️로 만들어짐**

*LFM2-350M으로 엣지 AI의 힘을 경험하세요!*

