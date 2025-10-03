# 🚀 LFM2-350M チャットインターフェース デプロイメントガイド

[中文版本](DEPLOYMENT.md) | [English](DEPLOYMENT_EN.md) | **日本語** | [한국어](DEPLOYMENT_KO.md) | [Français](DEPLOYMENT_FR.md) | [Español](DEPLOYMENT_ES.md)

---

## 📋 目次
- [システム要件](#システム要件)
- [クイックスタート](#クイックスタート)
- [詳細なインストール](#詳細なインストール)
- [設定オプション](#設定オプション)
- [トラブルシューティング](#トラブルシューティング)
- [パフォーマンス最適化](#パフォーマンス最適化)
- [本番環境デプロイメント](#本番環境デプロイメント)

---

## 🖥️ システム要件

### 最小要件
- **OS**: Windows 10以上、Linux、macOS
- **Python**: 3.8以上
- **メモリ**: 4GB RAM
- **ストレージ**: 2GB の空き容量
- **ネットワーク**: モデルファイルのダウンロード用

### 推奨構成
- **メモリ**: 8GB以上 RAM
- **GPU**: NVIDIA GPU（オプション、高速推論用）
- **ストレージ**: SSD（高速モデル読み込み用）

---

## ⚡ クイックスタート

### 1. リポジトリのクローンまたはモデルのダウンロード
```bash
# 方法1: Hugging Faceからダウンロード
hf download LiquidAI/LFM2-350M --local-dir LFM2-350M

# 方法2: Gitクローン
git clone https://huggingface.co/LiquidAI/LFM2-350M
```

### 2. 依存関係のインストール
```bash
pip install torch transformers gradio accelerate
```

### 3. インターフェースの実行
```bash
python gradio_chat.py
```

### 4. インターフェースへのアクセス
ブラウザを開いて http://localhost:7860 にアクセス

---

## 🔧 詳細なインストール

### ステップ 1: Python環境の設定

#### オプションA: Condaを使用（推奨）
```bash
# 新しい環境を作成
conda create -n lfm2-chat python=3.10
conda activate lfm2-chat

# PyTorchのインストール（CPU版）
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# PyTorchのインストール（GPU版 - CUDA 11.8）
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

#### オプションB: 仮想環境を使用
```bash
# 仮想環境の作成
python -m venv lfm2-env

# 環境の有効化 (Windows)
lfm2-env\Scripts\activate

# 環境の有効化 (Linux/macOS)
source lfm2-env/bin/activate
```

### ステップ 2: 依存関係のインストール
```bash
# コア依存関係
pip install transformers>=4.55.0
pip install gradio>=4.0.0
pip install torch>=2.0.0

# オプションの高速化パッケージ
pip install accelerate  # マルチGPUサポート
pip install flash-attn  # Flash Attention（GPUが必要）
```

### ステップ 3: モデルのダウンロード
```bash
# Hugging Face CLIのインストール
pip install huggingface_hub

# モデルのダウンロード
huggingface-cli download LiquidAI/LFM2-350M --local-dir ./
```

### ステップ 4: インストールの確認
```bash
python -c "import torch; print('PyTorch:', torch.__version__)"
python -c "import transformers; print('Transformers:', transformers.__version__)"
python -c "import gradio; print('Gradio:', gradio.__version__)"
```

---

## ⚙️ 設定オプション

### 環境変数
```bash
# デバイスの設定（オプション）
export CUDA_VISIBLE_DEVICES=0  # 最初のGPUを使用
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True  # メモリ最適化
```

### モデル設定
`gradio_chat.py`で修正：

```python
# デバイス設定
device_map = "auto"        # 自動デバイス割り当て
# device_map = "cpu"       # CPU使用を強制
# device_map = "cuda:0"    # 特定のGPUを使用

# 精度設定
torch_dtype = torch.bfloat16  # 推奨
# torch_dtype = torch.float16  # より省メモリ
# torch_dtype = torch.float32  # 高精度

# アテンションメカニズム（互換性のあるGPUが必要）
# attn_implementation = "flash_attention_2"
```

### ネットワーク設定
```python
# gradio_chat.pyのdemo.launch()で修正
demo.launch(
    server_name="0.0.0.0",    # 外部アクセスを許可
    server_port=7860,         # ポート番号
    share=True,               # パブリックリンクを作成
    auth=("admin", "pass123") # 認証を追加（オプション）
)
```

---

## 🛠️ トラブルシューティング

### 一般的な問題

#### 問題1: モデル読み込み失敗
```
エラー: OSError: [Errno 2] No such file or directory
```
**解決策**:
```bash
# モデルファイルが存在することを確認
ls -la *.safetensors config.json tokenizer.json

# モデルを再ダウンロード
hf download LiquidAI/LFM2-350M --local-dir ./
```

#### 問題2: メモリ不足
```
エラー: RuntimeError: CUDA out of memory
```
**解決策**:
```python
# 方法1: 精度を下げる
torch_dtype = torch.float16  # bfloat16から変更

# 方法2: CPUを使用
device_map = "cpu"

# 方法3: max_tokensを減らす
max_tokens = 256  # 512から減少
```

#### 問題3: Gradio起動失敗
```
エラー: ImportError: No module named 'gradio'
```
**解決策**:
```bash
# pipをアップグレード
pip install --upgrade pip

# gradioを再インストール
pip install gradio>=4.0.0

# バージョン競合をチェック
pip list | grep gradio
```

---

## 🚀 パフォーマンス最適化

### 1. モデル量子化（オプション）
```python
# 8ビット量子化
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

### 2. コンパイル最適化（PyTorch 2.0以上）
```python
# より良いパフォーマンスのためにモデルをコンパイル
model = torch.compile(model)
```

### 3. キャッシュ最適化
```python
# KVキャッシュを有効化
model.config.use_cache = True

# キャッシュを事前割り当て
model.generation_config.cache_implementation = "static"
```

---

## 🌐 本番環境デプロイメント

### Dockerデプロイメント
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
# ビルドと実行
docker build -t lfm2-chat .
docker run -p 7860:7860 lfm2-chat
```

### Nginxリバースプロキシ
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

### プロセス管理（Systemd）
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

## 📞 ヘルプの取得

- **公式ドキュメント**: https://huggingface.co/LiquidAI/LFM2-350M
- **Gradioドキュメント**: https://gradio.app/docs/
- **問題報告**: GitHub Issueを作成
- **コミュニティ**: Hugging Faceフォーラム

---

✨ **楽しいチャットを！**

