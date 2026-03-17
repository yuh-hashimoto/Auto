# 既存コードの取り込みガイド（このひな形に移植する）

このドキュメントは、すでに手元にある Appium + Python のコード（テスト、driver生成、Page Object など）を、このひな形へ**安全に取り込む**ためのガイドです。

## ゴール（取り込み後にできる状態）

- `pytest` で既存テストが実行できる
- 設定（Appium URL / capabilities）を `.env` と `config/capabilities.json` に寄せられる
- `src/auto_mobile/` を“共通ライブラリ置き場”として、テスト側から `import auto_mobile...` で呼べる

## まずやること（取り込み前の準備）

- **プロジェクトルート**（このフォルダ）で `pytest -q` が通ることを確認
- 既存コードは、最初は **コピー**で取り込む（移動ではなく）  
  → 壊れたときに戻せます

## 取り込みの基本ルール（どこに何を置くか）

- **テストコード**（`test_*.py` など）: `tests/`
- **共通処理（driver生成、待機、ユーティリティ等）**: `src/auto_mobile/`
- **Page Object**: `src/auto_mobile/pages/`（おすすめ）
- **環境依存の設定**:
  - Appium の URL など: `.env`（Git管理しない）
  - capabilities: `config/capabilities.json`（Git管理しない）
  - 共有用テンプレ: `.env.example` / `config/capabilities.example.json`（Git管理する）

## 取り込み手順（おすすめの順番）

### 1) 共通コードを `src/auto_mobile/` に入れる

例: 既存に `utils/` や `driver.py` がある場合、次のように配置します。

```text
src/auto_mobile/
  driver.py
  utils/
    waits.py
    selectors.py
  pages/
    login.py
```

### 2) import を `auto_mobile` 起点に直す

取り込みで一番ハマりやすいのが import です。基本は **絶対import（`auto_mobile` 起点）**に寄せると安定します。

- 例: `from utils.waits import wait_visible`
- → `from auto_mobile.utils.waits import wait_visible`

> このひな形は `pip install -e .`（編集可能インストール）を使うため、`src/auto_mobile` 配下は `import auto_mobile...` で参照しやすくなります。

### 3) テストを `tests/` に入れる（少しずつ）

- まずは 1ファイルだけ移して `pytest -q` を実行
- 通ったら次のファイル…のように **小分け**で進めると原因特定が簡単です

### 4) 設定の直書きをやめて `.env` と `capabilities.json` に寄せる

既存コードに「URL直書き」「capabilities直書き」がある場合、最終的には次へ寄せると運用が楽です。

- `.env` に `APPIUM_REMOTE_URL=http://127.0.0.1:4723`
- `config/capabilities.json` に capabilities
- コードは `src/auto_mobile/settings.py` の `load_settings()` を使う

## よくある詰まりポイント

- **import エラー**: 置き場所を変えると import パスが壊れる  
  → `auto_mobile` 起点の import に統一する
- **相対パス問題**: `config/...` が見つからない  
  → `C:\git\Auto`（プロジェクトルート）で `pytest` を実行する
- **機密のコミット**: ID/PW/トークンを Git に入れそう  
  → `.env` に寄せて、Git には `.env.example` のみを入れる

## 次のステップ（このひな形に合わせて整える）

- `tests/conftest.py` を作り、driver の fixture（起動/終了）をまとめる
- Page Object を `src/auto_mobile/pages/` に整理する
- レポート出力（例: Allure）を入れる場合は `reports/` 等を `.gitignore` に追加する
