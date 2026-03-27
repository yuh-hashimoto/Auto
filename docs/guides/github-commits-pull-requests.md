# 4. コミット、プッシュ、Pull Request

変更の記録からPull Requestを通じたレビューまでを学びます。この章では、効果的なコミット管理とコラボレーションの基本をカバーします。

## 4.1 効果的なコミット管理

### コミットの原則
- **小さく頻繁に**: 大きな変更を避け、論理的な単位でコミット
- **原子性**: 1つのコミットで1つの変更
- **完全性**: コミット後に動作する状態を保つ

### コミットメッセージの書き方

#### 基本構造
```
タイプ: 変更内容の簡潔な説明

詳細な説明（オプション）
- 変更点1
- 変更点2
```

#### タイプの例
- `feat`: 新機能
- `fix`: バグ修正
- `docs`: ドキュメント
- `style`: スタイル修正
- `refactor`: リファクタリング
- `test`: テスト
- `chore`: その他

#### 良いコミットメッセージの例
```
feat: Add user authentication with JWT tokens

- Implement login endpoint with email/password validation
- Add JWT token generation and verification
- Create middleware for protected routes
```

#### 悪いコミットメッセージの例
```
update
fix bug
changes
```

## 4.2 コミットの基本操作

### 変更のステージング
```bash
# 特定のファイルをステージング
git add filename.py

# すべての変更をステージング
git add .

# インタラクティブに選択
git add -p
```

### コミットの作成
```bash
# ステージングされた変更をコミット
git commit -m "feat: Add new login feature"

# ステージングをスキップしてコミット
git commit -a -m "fix: Correct typo in README"
```

### コミットの修正
```bash
# 最新コミットのメッセージ修正
git commit --amend -m "New commit message"

# 最新コミットに変更を追加
git add new-file.txt
git commit --amend --no-edit
```

## 4.3 プッシュと同期

### プッシュの基本
```bash
# 現在のブランチをプッシュ
git push

# 初回プッシュ時はupstream設定
git push -u origin feature/my-feature

# 強制プッシュ（注意して使用）
git push --force-with-lease
```

### リモート変更の取り込み
```bash
# リモート変更をフェッチ（マージしない）
git fetch origin

# リモート変更をプル（フェッチ＋マージ）
git pull

# リベースしながらプル
git pull --rebase
```

### リモートブランチの管理
```bash
# リモートブランチ一覧
git branch -r

# ローカルブランチの削除
git branch -d feature/old-feature

# リモートブランチの削除
git push origin --delete feature/old-feature
```

## 4.4 Pull Requestの作成

### Pull Requestとは
- コード変更の提案とレビュー
- ブランチ間のマージリクエスト
- チームでのコード品質確保

### PR作成の手順
1. 変更をコミットしてプッシュ
2. GitHubで「Compare & pull request」をクリック
3. タイトルと説明を入力
4. レビュアーを指定
5. ラベルを設定
6. 「Create pull request」をクリック

### PRの説明テンプレート
```markdown
## 概要
何を実装したか

## 変更内容
- 変更点1
- 変更点2

## テスト
- テストケース1: 結果
- テストケース2: 結果

## 確認事項
- [ ] ユニットテスト通過
- [ ] インテグレーションテスト通過
- [ ] ドキュメント更新
```

## 4.5 Pull Requestの運用

### レビュープロセス
1. **作成**: 変更をプッシュしてPR作成
2. **レビュー**: レビュアーがコードを確認
3. **コメント**: 改善点や質問をコメント
4. **修正**: 指摘された点を修正
5. **承認**: レビュアーが承認
6. **マージ**: mainブランチに統合

### レビュアーの役割
- コード品質のチェック
- セキュリティホールの発見
- パフォーマンスの確認
- テストカバレッジの確認

### PRの状態管理
- **Draft**: 下書き状態
- **Open**: レビュー中
- **Merged**: マージ済み
- **Closed**: 却下または手動クローズ

## 4.6 マージ戦略

### マージオプション
- **Merge commit**: マージコミットを作成
- **Squash and merge**: コミットを1つにまとめてマージ
- **Rebase and merge**: リベースしてマージ

### 各戦略の使い分け
- **Merge commit**: 履歴を残したい場合
- **Squash**: コミット履歴を簡潔に保つ
- **Rebase**: 線形的な履歴を保つ

## 4.7 実践: PRの作成

### 本プロジェクトでの実践
1. 新しいブランチを作成
   ```bash
   git checkout -b feature/add-readme-update
   ```

2. README.mdを更新
   ```bash
   echo "## New Section" >> README.md
   git add README.md
   git commit -m "docs: Add new section to README"
   ```

3. 変更をプッシュ
   ```bash
   git push -u origin feature/add-readme-update
   ```

4. GitHubでPull Requestを作成
   - タイトル: "Add new section to README"
   - 説明: "Added a new section explaining project features"

## 4.8 高度なコミットテクニック

### インタラクティブなrebase
```bash
# 過去5つのコミットを修正
git rebase -i HEAD~5
```

### コミットの分割
```bash
# コミットをリセットして再コミット
git reset HEAD~1
git add file1.txt
git commit -m "First part"
git add file2.txt
git commit -m "Second part"
```

### コミット履歴の確認
```bash
# 詳細なログ表示
git log --oneline --graph

# 特定の作者のコミット
git log --author="username"

# 日付範囲指定
git log --since="2024-01-01" --until="2024-01-31"
```

## 学習のポイント

- **良いコミットメッセージ**: 何が変わったかが明確に
- **小さなコミット**: レビューとロールバックが容易
- **定期的なプッシュ**: 変更の共有とバックアップ
- **PRの活用**: コード品質の確保

## 次のステップ

コミットとPRの基本を理解したら、[Issue管理](github-issues-management.md)に進みましょう。プロジェクト管理の方法を学びます。

---

**参考リンク**
- [About commits](https://docs.github.com/en/pull-requests/committing-changes-to-your-project-with-pull-requests/about-commits)
- [About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)