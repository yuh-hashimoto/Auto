# 8. セキュリティ機能とベストプラクティス

GitHubのセキュリティ機能と安全な運用方法を学びます。この章では、セキュリティスキャン、アクセス管理、運用ベストプラクティスをカバーします。

## 8.1 GitHubセキュリティの概要

### セキュリティの重要性
- **コードの保護**: 脆弱性の検知と修正
- **アクセスの管理**: 適切な権限設定
- **監査**: 変更履歴の追跡
- **コンプライアンス**: セキュリティ基準の遵守

### GitHubのセキュリティ機能
- **Dependabot**: 脆弱性アラート
- **CodeQL**: コードスキャン
- **Secret scanning**: シークレット検知
- **Branch protection**: ブランチ保護

## 8.2 Dependabotによる脆弱性管理

### Dependabotの設定
```yaml
# .github/dependabot.yml
version: 2
updates:
  - package-ecosystem: "pip"
    directory: "/"
    schedule:
      interval: "daily"
    open-pull-requests-limit: 10
    reviewers:
      - "security-team"
    assignees:
      - "security-team"
    labels:
      - "dependencies"
      - "security"
```

### 脆弱性アラートの管理
- **自動検知**: 新しい脆弱性の通知
- **PR自動作成**: 修正パッチの提案
- **優先度設定**: 深刻度の評価

### 対応フロー
1. アラート受信
2. 影響評価
3. 修正計画
4. テスト実施
5. デプロイ

## 8.3 CodeQLによるコードスキャン

### CodeQLの概要
- **静的解析**: コードのセキュリティチェック
- **言語サポート**: 多数の言語に対応
- **カスタムクエリ**: 独自のセキュリティルール

### 設定方法
```yaml
# .github/workflows/codeql.yml
name: "CodeQL"

on:
  push:
    branches: [ "main" ]
  pull_request:
    branches: [ "main" ]
  schedule:
    - cron: '0 6 * * 1'  # 毎週月曜日6時

jobs:
  analyze:
    name: Analyze
    runs-on: ubuntu-latest
    permissions:
      actions: read
      contents: read
      security-events: write

    steps:
    - name: Checkout repository
      uses: actions/checkout@v4

    - name: Initialize CodeQL
      uses: github/codeql-action/init@v2
      with:
        languages: python

    - name: Autobuild
      uses: github/codeql-action/autobuild@v2

    - name: Perform CodeQL Analysis
      uses: github/codeql-action/analyze@v2
```

## 8.4 シークレット管理

### Secret scanning
- **自動検知**: ハードコードされたシークレット
- **サポートパターン**: APIキー、パスワード、トークン
- **アラート通知**: セキュリティチームへの通知

### シークレットの安全な管理
```yaml
# ワークフローでの使用例
- name: Deploy
  run: |
    curl -H "Authorization: Bearer ${{ secrets.API_TOKEN }}" \
         https://api.example.com/deploy
  env:
    DATABASE_URL: ${{ secrets.DATABASE_URL }}
```

### シークレットのベストプラクティス
- **環境変数**: ハードコードを避ける
- **シークレット管理**: GitHub Secretsを使用
- **ローテーション**: 定期的な更新
- **最小権限**: 必要な権限のみ付与

## 8.5 アクセス制御と権限管理

### ロールベースアクセス制御
- **Owner**: 完全な管理者権限
- **Admin**: リポジトリ設定を含む管理
- **Write**: コードの読み書き
- **Read**: 読み取り専用

### チームとOrganization
- **Organization**: 複数リポジトリの管理
- **Team**: グループベースの権限管理
- **SSO**: シングルサインオン

### CODEOWNERSファイル
```
# ファイル所有者の定義
* @admin-team
*.py @python-team
src/auto_mobile/ @mobile-dev-team
.github/ @devops-team
```

## 8.6 監査ログとコンプライアンス

### 監査ログの活用
- **アクティビティ追跡**: すべての操作の記録
- **セキュリティ調査**: 不審な活動の検知
- **コンプライアンス**: 監査要件の対応

### ログの確認方法
1. Settings > Audit log
2. フィルター適用
3. エクスポート

### 保持期間
- **Organization**: 7年間
- **Personal**: 1年間

## 8.7 セキュリティポリシー

### SECURITY.mdの作成
```markdown
# Security Policy

## Supported Versions
Currently supported versions with security updates:

| Version | Supported          |
| ------- | ------------------ |
| 2.1.x   | :white_check_mark: |
| 2.0.x   | :white_check_mark: |
| < 2.0   | :x:                |

## Reporting a Vulnerability

If you discover a security vulnerability, please report it to us:

1. **Do not** create a public issue
2. Email security@example.com with details
3. We will acknowledge within 48 hours
4. We will provide regular updates
5. We will credit you (if desired) after fix

## Security Updates
- Security updates are released as patch versions
- Critical fixes may result in new minor versions
- Subscribe to security advisories
```

## 8.8 運用ベストプラクティス

### 開発時のセキュリティ
- **定期的な依存関係更新**
- **コードレビューの実施**
- **自動テストの実行**
- **脆弱性スキャンの活用**

### インシデント対応
1. **検知**: セキュリティイベントの監視
2. **評価**: 影響範囲の把握
3. **対応**: 修正と緩和策の実施
4. **学習**: 再発防止策の検討

### トレーニングと意識向上
- **セキュリティトレーニング**: 定期的な教育
- **ガイドライン**: セキュリティポリシーの周知
- **フィッシング対策**: セキュリティ意識の向上

## 8.9 実践: セキュリティ設定

### 本プロジェクトでの実践
1. Dependabotの設定
   ```yaml
   # .github/dependabot.yml
   version: 2
   updates:
     - package-ecosystem: "pip"
       directory: "/"
       schedule:
         interval: "weekly"
   ```

2. セキュリティポリシーの作成
   ```markdown
   # docs/SECURITY.md
   # セキュリティポリシーの内容
   ```

3. ブランチ保護の設定
   - Settings > Branches
   - mainブランチの保護設定

4. CodeQLの有効化
   - Settings > Security & analysis
   - Code scanning alertsを有効化

## 8.10 高度なセキュリティ機能

### セキュリティアドバイザリ
- **脆弱性の公開管理**
- **CVE番号の取得**
- **修正の調整**

### プライベート脆弱性レポート
- **非公開での報告**
- **安全な議論**
- **協調的な修正**

### サプライチェーンセキュリティ
- **依存関係の検証**
- **ビルドの完全性**
- **署名付きコミット**

## 学習のポイント

- **予防重視**: 脆弱性の事前検知
- **迅速対応**: アラートの即時対応
- **継続監視**: セキュリティの継続的改善
- **チーム教育**: セキュリティ意識の向上

## まとめ

GitHub運用の包括的なガイドを学習しました。この知識を活かして、安全で効率的な開発環境を構築してください。

---

**参考リンク**
- [GitHub Security](https://docs.github.com/en/code-security)
- [OWASP Guidelines](https://owasp.org/www-project-developer-guide/)
- [Security Best Practices](https://docs.github.com/en/code-security/getting-started/securing-your-repository)