# 3. ブランチング戦略とワークフロー

効率的な開発を行うためのブランチング戦略とワークフローを学びます。この章では、Git FlowとGitHub Flowを中心に実践的な運用方法をカバーします。

## 3.1 ブランチングの重要性

### なぜブランチが必要か
- **並行開発**: 複数機能を同時に開発
- **リスク分散**: mainブランチの安定性を保つ
- **コードレビューの実現**: 変更を安全に統合
- **ロールバックの容易さ**: 問題発生時の迅速な対応

### ブランチの種類
- **main/master**: 本番環境に相当する安定版
- **develop**: 開発中の統合ブランチ
- **feature**: 新機能開発用ブランチ
- **hotfix**: 緊急修正用ブランチ
- **release**: リリース準備用ブランチ

## 3.2 GitHub Flow

### GitHub Flowの概要
GitHubが提唱するシンプルなワークフロー：
1. mainブランチから作業開始
2. 機能ごとにブランチを作成
3. 定期的にプッシュ
4. Pull Requestでレビュー
5. mainブランチにマージ

### GitHub Flowの利点
- **シンプル**: 複雑なルールが少ない
- **高速**: リリースサイクルが短い
- **コラボレーション**: PRベースの開発

### 本プロジェクトでの適用
本プロジェクトではGitHub Flowを採用：
- `main`: 安定版
- `feature/*`: 機能開発ブランチ

## 3.3 ブランチの基本操作

### ブランチの作成
```bash
# 新しいブランチを作成して切り替え
git checkout -b feature/new-feature

# 既存ブランチから作成
git branch feature/another-feature
git checkout feature/another-feature
```

### ブランチの確認
```bash
# 現在のブランチ確認
git branch

# リモートブランチも含めて確認
git branch -a
```

### ブランチの切り替え
```bash
# 既存ブランチに切り替え
git checkout main

# 新しいブランチを作成して切り替え
git checkout -b feature/login-function
```

## 3.4 ブランチのマージ

### Fast-forwardマージ
```bash
# mainブランチに切り替え
git checkout main

# featureブランチをマージ
git merge feature/new-feature
```

### Merge Commit
```bash
# マージコミットを作成
git merge --no-ff feature/new-feature
```

### Squashマージ
```bash
# 複数のコミットを1つにまとめてマージ
git merge --squash feature/new-feature
git commit -m "Add new feature"
```

## 3.5 コンフリクトの解決

### コンフリクトが発生する状況
- 同じファイルの同じ行を変更
- ファイルの削除と変更の競合
- バイナリファイルの変更

### コンフリクト解決の手順
1. コンフリクト発生を確認
   ```bash
   git status
   ```

2. コンフリクトファイルを開いて編集
   ```
   <<<<<<< HEAD
   現在のブランチの内容
   =======
   マージするブランチの内容
   >>>>>>> feature/branch-name
   ```

3. 適切な内容を選択・編集
4. 変更をステージング
   ```bash
   git add conflicted-file.txt
   ```

5. コミット
   ```bash
   git commit
   ```

### コンフリクト回避のTips
- 小さなコミットを心がける
- 定期的にプルして同期
- チームで変更箇所を共有

## 3.6 保護ブランチの設定

### 保護ブランチとは
- mainブランチへの直接プッシュを禁止
- レビュー必須の設定
- ステータスチェックの要求

### 設定方法
1. リポジトリのSettings > Branches
2. 「Add rule」をクリック
3. ブランチ名パターンを入力（例: `main`）
4. 以下の設定を有効化：
   - Require pull request reviews
   - Require status checks
   - Include administrators

### 本プロジェクトでの設定確認
本プロジェクトのブランチ保護設定を確認してみましょう。

## 3.7 ブランチ運用ルール

### ブランチ命名規則
- `feature/機能名`: 新機能開発
- `bugfix/バグ名`: バグ修正
- `hotfix/修正内容`: 緊急修正
- `refactor/対象`: リファクタリング

### 運用ルール
- mainブランチには直接コミットしない
- 作業開始前に最新のmainをプル
- 定期的にプッシュして変更を共有
- 完了したらPull Requestを作成

## 3.8 実践: ブランチ操作

### 本プロジェクトでの実践
1. 現在のブランチ確認
   ```bash
   git branch
   ```

2. 新しいfeatureブランチ作成
   ```bash
   git checkout -b feature/add-documentation
   ```

3. 変更をコミット
   ```bash
   echo "# New documentation" > docs/new-guide.md
   git add docs/new-guide.md
   git commit -m "Add new documentation guide"
   ```

4. ブランチをプッシュ
   ```bash
   git push -u origin feature/add-documentation
   ```

## 3.9 高度なブランチングテクニック

### Rebaseの活用
```bash
# ブランチを最新のmainにリベース
git checkout feature/my-feature
git rebase main
```

### Cherry-pick
```bash
# 特定のコミットのみを適用
git cherry-pick commit-hash
```

### Stashの使用
```bash
# 作業中の変更を一時保存
git stash

# 変更を復元
git stash pop
```

## 学習のポイント

- **シンプルなFlow**: GitHub Flowで基本を学ぶ
- **定期的な同期**: コンフリクトを最小限に
- **明確な命名**: ブランチ名で目的がわかる
- **保護ブランチ**: mainブランチの安定性を確保

## 次のステップ

ブランチング戦略を理解したら、[コミット、プッシュ、Pull Request](github-commits-pull-requests.md)に進みましょう。実際の変更共有の方法を学びます。

---

**参考リンク**
- [GitHub Flow](https://docs.github.com/en/get-started/quickstart/github-flow)
- [About branches](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-branches)