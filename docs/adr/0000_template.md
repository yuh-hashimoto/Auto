# ADR 0000: タイトル（テンプレ）

- **Status**: Proposed / Accepted / Deprecated
- **Date**: YYYY-MM-DD

## Context（背景）

なぜこの意思決定が必要になったか。前提条件、制約、現状の問題を簡潔に書きます。

- 例: テストが Flaky で安定しない
- 例: driver の生成場所がバラバラで保守が難しい

## Decision（決定）

何を採用/不採用にするか、結論を一文で書きます。

- 例: driver は pytest fixture（`tests/conftest.py`）で生成し、テストは fixture を受け取る

## Options considered（検討した選択肢）

- Option A:
  - Pros:
  - Cons:
- Option B:
  - Pros:
  - Cons:

## Consequences（結果・影響）

この決定により起きること（良い/悪い/注意点）を書きます。

- 良い影響:
- 悪い影響:
- 運用上の注意:

## Links（関連リンク）

- 関連Issue/PR:
- 関連ドキュメント:
