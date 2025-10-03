# 🤖 LFM2-350M インタラクティブチャットインターフェース

[English](README_EN.md) | [中文](README_ZH.md) | **日本語** | [한국어](README_KO.md) | [Français](README_FR.md) | [Español](README_ES.md)

![LFM2-350M](https://img.shields.io/badge/モデル-LFM2--350M-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![Gradio](https://img.shields.io/badge/インターフェース-Gradio-orange)
![License](https://img.shields.io/badge/ライセンス-LFM--1.0-red)

---

## 🌟 特徴

- **🚀 高速推論** - 3倍速いトレーニング、Qwen3比較でCPUで2倍速いデコード
- **🌍 多言語対応** - 8言語サポート：日本語、英語、中国語、韓国語、フランス語、ドイツ語、アラビア語、スペイン語
- **💡 スマートチャット** - クリエイティブライティング、データ抽出、RAGタスクに最適
- **⚡ エッジ最適化** - CPU/GPU/NPUで効率的動作、モバイル、ラップトップ、車載デプロイメント対応
- **🎨 美しいUI** - モダンなGradioウェブインターフェース、リアルタイムパラメータ調整
- **🔧 簡単セットアップ** - ワンクリックインストールとデプロイメント

---

## 📸 スクリーンショット

### メインチャットインターフェース
![チャットインターフェース](https://via.placeholder.com/800x400/1e3a8a/ffffff?text=LFM2-350M+チャットインターフェース)

### パラメータコントロール
![パラメータ](https://via.placeholder.com/400x600/059669/ffffff?text=リアルタイムパラメータ)

---

## 🚀 クイックスタート

### 1. モデルのダウンロード
```bash
# Hugging Face CLIを使用（推奨）
hf download LiquidAI/LFM2-350M --local-dir LFM2-350M
cd LFM2-350M

# またはgitでクローン
git clone https://huggingface.co/LiquidAI/LFM2-350M
cd LFM2-350M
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
ブラウザを開く：**http://localhost:7860**

---

## 💬 使用例

### 基本的な会話
```
ユーザー：人工知能とは何ですか？
アシスタント：人工知能（AI）は、通常人間の知能を必要とするタスクを実行できる機械を作ることを目指すコンピュータサイエンスの分野です...
```

### クリエイティブライティング
```
ユーザー：春についての短い詩を書いて
アシスタント：桜咲く
風やわらか
新緑映え
命あふれて
```

### 多言語サポート
```
ユーザー：What is quantum computing?
アシスタント：Quantum computing is a type of computation that harnesses quantum mechanics...

ユーザー：量子计算是什么？
アシスタント：量子计算是一种基于量子力学原理的计算方式...
```

---

## 🛠️ インターフェース機能

### 🎯 リアルタイムパラメータ
- **Temperature** (0.1-2.0) - 創造性の制御
- **Max Tokens** (50-1000) - 応答の長さ
- **Min P** (0.01-0.5) - 出力の精度
- **Repetition Penalty** (1.0-1.5) - 繰り返し回避
- **System Prompt** - AI動作のカスタマイズ

### 🔄 インタラクティブコントロール
- **履歴クリア** - 会話のリセット
- **モデル再読み込み** - モデル状態の更新
- **例題** - クイックスタートテンプレート
- **パラメータプリセット** - 最適化設定

### 📱 レスポンシブデザイン
- モダンなチャット吹き出し
- リアルタイム入力インジケーター
- モバイルフレンドリーインターフェース
- ダーク/ライトテーマサポート

---

## 📊 モデル情報

| プロパティ | 値 |
|------------|-----|
| **モデル名** | LiquidAI LFM2-350M |
| **パラメータ数** | 354M |
| **アーキテクチャ** | 16層（10畳み込み + 6注意力） |
| **コンテキスト長** | 32,768トークン |
| **語彙** | 65,536トークン |
| **精度** | bfloat16 |
| **対応言語** | 日、英、中、韓、仏、独、アラビア、西 |

---

## 🎯 使用ケース

### 💼 ビジネスアプリケーション
- **カスタマーサポート** - 自動Q&Aシステム
- **コンテンツ作成** - マーケティングコピー、ブログ、SNS
- **データ分析** - 文書からのインサイト抽出
- **翻訳** - 多言語コミュニケーション

### 🎓 教育用途
- **個別指導** - パーソナライズされた学習支援
- **言語学習** - 会話練習
- **研究** - 情報統合
- **クリエイティブライティング** - 物語と詩の生成

### 🔬 開発・研究
- **RAGシステム** - 検索拡張生成
- **チャットボット** - 会話AI開発
- **エッジデプロイメント** - モバイルおよびIoTアプリケーション
- **ファインチューニング** - カスタムドメイン適応

---

## 📋 システム要件

### 最小要件
- **OS**：Windows 10+、Linux、macOS
- **Python**：3.8+
- **RAM**：4GB
- **ストレージ**：2GB使用可能領域

### 推奨構成
- **RAM**：パフォーマンス向上のため8GB+
- **GPU**：高速推論のためNVIDIA GPU
- **ストレージ**：高速読み込みのためSSD

---

## 🔧 設定

### 環境変数
```bash
# GPU設定
export CUDA_VISIBLE_DEVICES=0

# メモリ最適化
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
```

### モデル設定
```python
# 精度オプション
torch_dtype = torch.bfloat16  # 推奨
torch_dtype = torch.float16   # メモリ効率
torch_dtype = torch.float32   # 高精度

# デバイスオプション
device_map = "auto"    # 自動割り当て
device_map = "cpu"     # CPUのみ
device_map = "cuda:0"  # 特定のGPU
```

---

## 📚 ドキュメント

- **[デプロイメントガイド](DEPLOYMENT_JA.md)** - 完全なセットアップ手順
- **[トラブルシューティング](DEPLOYMENT_JA.md#トラブルシューティング)** - 一般的な問題と解決策
- **[パフォーマンスチップス](DEPLOYMENT_JA.md#パフォーマンス最適化)** - 最適化ガイド
- **[本番デプロイ](DEPLOYMENT_JA.md#本番環境デプロイメント)** - 本番環境設定

---

## 🤝 コントリビューション

コントリビューションを歓迎します！協力方法：

1. **🐛 バグ報告** - 詳細な問題レポートの送信
2. **✨ 機能提案** - 新機能のプロポーズ
3. **📖 ドキュメント改善** - ドキュメントの強化
4. **🔧 プルリクエスト** - コード改善と修正

### 開発環境設定
```bash
# リポジトリクローン
git clone <your-fork>
cd LFM2-350M

# dev依存関係インストール
pip install -e .[dev]

# テスト実行
pytest tests/

# コードフォーマット
black gradio_chat.py
```

---

## 📄 ライセンス

このプロジェクトは**LFMオープンライセンスv1.0**の下でライセンスされています。詳細は[LICENSE](LICENSE)をご覧ください。

---

## 🙏 謝辞

- **[Liquid AI](https://www.liquid.ai/)** - 素晴らしいLFM2-350Mモデルの提供
- **[Hugging Face](https://huggingface.co/)** - transformersライブラリとモデルホスティング
- **[Gradio](https://gradio.app/)** - 美しいウェブインターフェースフレームワーク
- **コミュニティ貢献者** - テストとフィードバック

---

## 📞 サポート

- **🌐 公式ウェブサイト**：https://www.liquid.ai/
- **📖 モデルカード**：https://huggingface.co/LiquidAI/LFM2-350M
- **💬 コミュニティ**：Hugging Faceディスカッション
- **🐛 問題報告**：GitHub Issues

---

## ⭐ スター履歴

このプロジェクトが役立つと思ったら、スターをお願いします！

[![Star History Chart](https://api.star-history.com/svg?repos=your-username/lfm2-chat&type=Date)](https://star-history.com/#your-username/lfm2-chat&Date)

---

**AIコミュニティのために❤️で作られました**

*LFM2-350Mでエッジアイの力を体験してください！*

