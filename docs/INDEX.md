# docs（要求分析〜設計ドキュメント）

このフォルダは、**要求分析 / 要件定義 / 基本設計 / 詳細設計**などの成果物を、コードと同じリポジトリで管理するための置き場です。

## なぜ同じリポジトリで管理するのか

- 要件・設計と実装の **整合性を取りやすい**（同じブランチで一緒に変更できる）
- 「いつ」「どの要件変更で」実装が変わったかを **Gitで追跡できる**
- 小規模〜中規模の自動化プロジェクトでは、分離するより運用が軽いことが多い

※ 会社ルールでドキュメントを別リポジトリ/別場所に置く必要がある場合は、それに合わせてください。

## フォルダ構成（例）

- `01_requirements/`: 要求分析・要件定義（スコープ、対象、非対象、前提、用語、受入条件など）
- `02_basic_design/`: 基本設計（全体構成、責務分割、データ/設定方針、例外方針、テスト方針など）
- `03_detail_design/`: 詳細設計（具体的なクラス/モジュール構成、ページ構成、API、命名、規約など）
- `adr/`: ADR（Architecture Decision Record：重要な設計判断のメモ）
- `DailyReport/`: 日報（作業記録）

## テンプレート

- `01_requirements/00_template.md`
- `02_basic_design/00_template.md`
- `03_detail_design/00_template.md`
- `adr/0000_template.md`

## ガイド（手順書）

- `guides/GUIDES.md`（目次）
- 手作業セットアップ: `guides/MANUAL_SETUP.md`
- 既存コード取り込み: `guides/INTEGRATING_EXISTING_CODE.md`
- Git運用（PR運用）: `guides/GIT_WORKFLOW.md`

## 日報

- `DailyReport/INDEX.md`

## ADR（adr/）の書き方（最低限）

- 1件1ファイル（例: `adr/0001-driver-fixture.md`）
- 書く項目の例:
  - Context（背景）
  - Decision（決定）
  - Consequences（結果・影響）
