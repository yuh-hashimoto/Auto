# Git運用ガイド（将来のPull Request運用に向けて）

このドキュメントは、このリポジトリを **チームで運用**する際に困りにくいように、最低限の Git ルールをまとめたものです。

## 1. 目的

- 変更の意図を残し、レビューしやすくする
- 「何を」「いつ」「なぜ」変えたかを追えるようにする
- 事故（秘密情報のコミット、壊れる変更の混入）を減らす

## 2. ブランチ運用（おすすめ）

- **main**: 常に安定（動く）状態
- **feature ブランチ**: 変更はここで行う
  - 命名例: `feature/login-smoke`, `fix/flaky-wait`, `docs/add-basic-design`

> 現在ブランチ名が `master` の場合、将来的に `main` に変更してもOKです（会社のルールに合わせてください）。

## 3. 作業の流れ（Pull Request）

1. `main` を最新化
2. feature ブランチを作る
3. 変更する（小さく区切る）
4. ローカルで確認（最低限 `pytest -q`）
5. コミットして push
6. Pull Request を作成
7. レビュー反映
8. マージ

## 4. コミットメッセージ（おすすめ）

迷ったら、次の型だけで十分です。

- `feat: ...` 機能追加
- `fix: ...` バグ修正
- `chore: ...` 雑務（依存更新、設定、リネーム等）
- `docs: ...` ドキュメント
- `test: ...` テスト追加/修正
- `refactor: ...` 振る舞いを変えない整理

例:

- `feat: add login smoke test`
- `fix: stabilize wait for element`
- `docs: add integrating existing code guide`

## 5. PRのサイズ感（重要）

- **1PR = 1目的** を基本にします（レビューが楽）
- 大きすぎる場合は PR を分割します

## 6. PR作成時のチェック（最低限）

- [ ] `pytest -q` が通る
- [ ] `.env` や `config/capabilities.json` など **環境依存/機密**をコミットしていない
- [ ] 変更理由が PR 説明に書いてある
- [ ] 動作確認の観点（手動でもOK）が書いてある

## 7. レビュー観点（例）

- 目的に対して変更が最小になっているか
- テストが安定する書き方（待機、要素特定、リトライ）
- Page Object / 共通処理の責務が適切か
- 設定値の直書きがないか（`.env` / `capabilities.json` へ寄せる）

## 8. 事故を防ぐための運用メモ

- `.env` は Git 管理しない（`.env.example` のみ）
- `config/capabilities.json` は Git 管理しない（`capabilities.example.json` のみ）
- 端末依存の成果物（スクショ/動画/レポート）は `reports/` 等に寄せて `.gitignore` する
