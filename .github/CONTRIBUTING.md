# Contributing（開発参加ガイド）

このリポジトリに変更を入れるときの最低限のルールです。

## 開発環境

- Windows 10/11
- Python 3.10+

## セットアップ

```powershell
.\scripts\bootstrap.ps1
.\.venv\Scripts\Activate.ps1
pytest -q
```

## ブランチ

- `main`（または `master`）に直接コミットしない
- `feature/...` / `fix/...` / `docs/...` のブランチを作る

## テスト

PR を出す前に最低限これを通します。

```powershell
pytest -q
```

## 秘密情報

- `.env`、`config/capabilities.json`、スクショ/動画/ログなどは **原則コミットしない**
- 共有したい設定は `.env.example` や `config/capabilities.example.json` を更新する

## PR（Pull Request）

`.github/PULL_REQUEST_TEMPLATE.md` の項目を埋めてください。
