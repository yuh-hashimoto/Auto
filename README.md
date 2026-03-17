# Auto Mobile (Appium + Python) ひな形

このリポジトリは、**Appium＋Python でモバイルアプリ自動化**を始めるための Git 管理用ひな形です。  
実際のテストコードやページオブジェクトは、あなたがこの中に追加していく想定です。

## 前提

- Windows 10/11
- Python 3.11+（推奨）
- Appium サーバー（Appium 2 系推奨）
- Android Studio（Android を触る場合）/ Xcode（iOS を触る場合）

## フォルダ構成


- `src/auto_mobile/`: Python パッケージ本体（あなたのコード置き場）
- `tests/`: pytest のテスト置き場
- `config/`: capabilities など設定の雛形
- `scripts/`: セットアップや実行補助スクリプト

## セットアップ（Windows / PowerShell）

```powershell
.\scripts\bootstrap.ps1
```

うまくいかない場合は手動でもOKです。

```powershell
py -m venv .venv   # ない場合は python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -U pip
pip install -e .[dev]
```

## 実行（例）

```powershell
.\.venv\Scripts\Activate.ps1
pytest -q
```

## 設定（例）

- `config/capabilities.example.json` をコピーして `config/capabilities.json` を作り、端末やアプリに合わせて編集してください。
- `.env.example` をコピーして `.env` を作り、Appium の URL などを設定できます（`.env` は Git 管理しません）。

## 既存コードを組み込む（移植）ときの考え方

既に作成済みのコードをこのひな形へ入れるときは、次のルールで整理すると安全です。

- **テスト**: `tests/` に入れる（`test_*.py` など）
- **共通処理（driver生成、待機、ユーティリティ、Page Object など）**: `src/auto_mobile/` に入れる
- **環境依存の値（URL、認証、capabilities）**: `.env` と `config/capabilities.json` に寄せる（Git管理しない）
- **import**: できるだけ `import auto_mobile...` の形に統一する

詳細手順は `docs/guides/INTEGRATING_EXISTING_CODE.md` を参照してください。

## ドキュメント（要求分析〜設計）を一緒に管理したい場合

要求分析 / 要件定義 / 基本設計 / 詳細設計などを **このリポジトリ内で管理**する場合は、`docs/` 配下に置くのがおすすめです。  
ひな形として `docs/INDEX.md` とフォルダを用意しています。

## Git運用（将来のPull Request）

- Gitの最低限ルール: `docs/guides/GIT_WORKFLOW.md`
- 変更参加の手順: `.github/CONTRIBUTING.md`
- PR/Issueのテンプレ: `.github/` 配下

## 次にやると良いこと

- Appium の接続（Android/iOS）を1回通す
- `driver` 生成（Remote URL、capabilities）を `src/auto_mobile/` に実装
- Page Object を追加してテストを増やす
