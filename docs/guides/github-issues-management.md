# 5. Issue管理

プロジェクトのタスク管理とバグトラッキングを学びます。この章では、Issueの効果的な運用方法とプロジェクト管理のテクニックをカバーします。

## 5.1 Issueの基本概念

### Issueとは
- バグ報告、タスク管理、機能リクエスト
- 議論の場として機能
- Pull Requestと連携

### Issueの利点
- **透明性**: 誰でも進捗を確認可能
- **追跡性**: 変更履歴が残る
- **コラボレーション**: チームでの議論が可能

### Issueの種類
- **Bug**: バグ報告
- **Feature**: 新機能リクエスト
- **Enhancement**: 機能改善
- **Question**: 質問
- **Documentation**: ドキュメント関連

## 5.2 Issueの作成

### Issue作成の手順
1. リポジトリの「Issues」タブを開く
2. 「New issue」をクリック
3. タイトルを入力
4. 本文に詳細を記載
5. ラベルを設定
6. 担当者を割り当て
7. マイルストーンを設定

### 効果的なIssueの書き方

#### バグ報告のテンプレート
```markdown
## 概要
何が起こったか簡潔に

## 再現手順
1. ステップ1
2. ステップ2
3. ステップ3

## 期待される動作
どう動くべきか

## 実際の動作
どう動いたか

## 環境
- OS: Windows 10
- Browser: Chrome 91
- Version: 1.2.3

## 追加情報
スクリーンショットやログ
```

#### 機能リクエストのテンプレート
```markdown
## 概要
どのような機能を希望するか

## 背景
なぜこの機能が必要か

## 提案内容
具体的な機能仕様

## 代替案
他の解決方法

## 追加情報
参考資料やモックアップ
```

## 5.3 ラベルとマイルストーン

### ラベルの活用
- **bug**: バグ修正
- **enhancement**: 機能改善
- **documentation**: ドキュメント
- **good first issue**: 初心者向け
- **help wanted**: 助けが必要
- **priority/high**: 高優先度

### カスタムラベルの作成
1. リポジトリのIssuesタブ > Labels
2. 「New label」をクリック
3. 名前、説明、色を設定

### マイルストーンの設定
- リリース単位でのグループ化
- 期日の設定
- 進捗の可視化

## 5.4 Issueテンプレート

### テンプレートの作成
1. `.github/ISSUE_TEMPLATES/`フォルダ作成
2. テンプレートファイルを配置

#### バグ報告テンプレート例
```markdown
---
name: Bug report
about: Create a report to help us improve
title: '[BUG] '
labels: bug
assignees: ''

---

**Describe the bug**
A clear and concise description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. Scroll down to '....'
4. See error

**Expected behavior**
A clear and concise description of what you expected to happen.

**Screenshots**
If applicable, add screenshots to help explain your problem.

**Environment:**
 - OS: [e.g. iOS]
 - Browser [e.g. chrome, safari]
 - Version [e.g. 22]

**Additional context**
Add any other context about the problem here.
```

## 5.5 IssueとPull Requestの連携

### 自動クローズ
コミットメッセージにIssue番号を記載：
```
fix: Resolve login issue

Closes #123
```

### ブランチとIssueの関連付け
- ブランチ名にIssue番号を含める
- 例: `feature/123-add-login-function`

### プロジェクトボードでの管理
- Issueをカードとして管理
- ステータスを視覚化
- ワークフローの自動化

## 5.6 プロジェクトボード

### ボードの作成
1. リポジトリの「Projects」タブ
2. 「New project」をクリック
3. テンプレートを選択またはカスタム作成

### ボードの構成
- **To do**: 未着手
- **In Progress**: 作業中
- **Done**: 完了

### 自動化の設定
- Issue作成時に自動でカード追加
- ラベル変更で列移動
- PRマージで完了ステータス

## 5.7 Issueの検索とフィルタリング

### 検索機能
```
is:open label:bug assignee:username
is:closed created:>2024-01-01
author:username mentions:team
```

### フィルターの活用
- **Assignee**: 担当者でフィルター
- **Label**: ラベルでフィルター
- **Milestone**: マイルストーンでフィルター
- **Author**: 作成者でフィルター

## 5.8 実践: Issue管理

### 本プロジェクトでの実践
1. 新しいIssueを作成
   - タイトル: "Add automated test for login function"
   - ラベル: `enhancement`
   - 本文: 詳細な仕様記述

2. Issueテンプレートの作成
   ```bash
   mkdir -p .github/ISSUE_TEMPLATES
   ```

3. プロジェクトボードの設定
   - 新しいプロジェクト作成
   - Issueをカードとして追加

## 5.9 高度なIssue管理

### Issueの依存関係
- ブロックされているIssueの管理
- 順序立てたタスク実行

### 定期的なメンテナンス
- 古いIssueのクローズ
- ラベルの整理
- テンプレートの更新

### メトリクスの活用
- Issue作成数
- 解決時間
- 担当者別の生産性

## 学習のポイント

- **明確な記述**: 再現手順と期待動作を明確に
- **適切なラベル**: 検索と分類が容易に
- **テンプレート活用**: 一貫性のあるIssue作成
- **定期的な整理**: アクティブなIssueのみを維持

## 次のステップ

Issue管理を理解したら、[コラボレーション機能](github-collaboration.md)に進みましょう。チーム開発でのコミュニケーション方法を学びます。

---

**参考リンク**
- [About issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/about-issues)
- [Creating issue templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-issue-template-for-your-repository)