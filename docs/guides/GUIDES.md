# guides（手順書の目次）

このフォルダは「どう作業するか」「どう運用するか」といった **手順書**をまとめます。  
迷ったらまずここから辿ってください。

## まず最初に読む（おすすめ順）

1. **`MANUAL_SETUP.md`**
   - ひな形が何のためにあるか、各ファイルの目的、手作業で再現する手順
2. **`INTEGRATING_EXISTING_CODE.md`**
   - 既存のAppium/Pythonコードをこの構成に取り込む手順（置き場所・import・設定の寄せ方）
3. **`GIT_WORKFLOW.md`**
   - 将来PR運用をするための最低限のGitルール（ブランチ、PR、コミット）

## よくある目的別リンク

- **「とにかく動かしたい」**: `MANUAL_SETUP.md` の「セットアップ」→ `pytest -q`
- **「既存コードを入れたい」**: `INTEGRATING_EXISTING_CODE.md` の「取り込み手順」
- **「チーム運用したい」**: `GIT_WORKFLOW.md` と `.github/CONTRIBUTING.md`

## ドキュメント（要求分析〜設計）

要求分析/設計ドキュメントは `docs/` 直下にあります。

- `docs/INDEX.md`（全体の入口）
- `docs/01_requirements/`（要件定義テンプレ）
- `docs/02_basic_design/`（基本設計テンプレ）
- `docs/03_detail_design/`（詳細設計テンプレ）
- `docs/adr/`（設計判断のメモ：ADR）
