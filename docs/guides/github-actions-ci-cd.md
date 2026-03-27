# 7. GitHub ActionsとCI/CD

継続的インテグレーションと継続的デプロイを学びます。この章では、GitHub Actionsによる自動化ワークフローとCI/CDパイプラインの構築をカバーします。

## 7.1 GitHub Actionsの概要

### GitHub Actionsとは
- GitHubが提供するCI/CDプラットフォーム
- リポジトリ内のワークフロー自動化
- イベント駆動型の実行

### 主な利点
- **統合性**: GitHubとシームレスに連携
- **柔軟性**: 多様なアクションとワークフロー
- **無料枠**: パブリックリポジトリは無料

### 基本概念
- **ワークフロー**: 自動化の定義ファイル
- **ジョブ**: ワークフロー内の実行単位
- **ステップ**: ジョブ内の個別処理
- **アクション**: 再利用可能な処理

## 7.2 ワークフローの作成

### ワークフローファイルの配置
```
.github/
└── workflows/
    ├── ci.yml          # 継続的インテグレーション
    ├── cd.yml          # 継続的デプロイ
    └── release.yml     # リリース自動化
```

### 基本的なワークフロー構造
```yaml
name: CI Pipeline

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.9'
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
      - name: Run tests
        run: pytest
```

## 7.3 継続的インテグレーション（CI）

### CIの目的
- コード品質の自動チェック
- テストの自動実行
- ビルドの自動化

### PythonプロジェクトのCI設定
```yaml
name: Python CI

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.8, 3.9, '3.10']

    steps:
    - uses: actions/checkout@v4
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
    - name: Run tests with coverage
      run: |
        pip install pytest-cov
        pytest --cov=./ --cov-report=xml
    - name: Upload coverage to Codecov
      uses: codecov/codecov-action@v3
```

## 7.4 継続的デプロイ（CD）

### CDの目的
- 自動デプロイ
- リリースの自動化
- 環境ごとの管理

### デプロイワークフロー例
```yaml
name: Deploy to Production

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    steps:
      - uses: actions/checkout@v4
      - name: Deploy to server
        run: |
          echo "Deploying to production..."
          # デプロイコマンド
```

## 7.5 テスト自動化

### ユニットテストの実行
```yaml
- name: Run unit tests
  run: |
    python -m pytest tests/ -v --tb=short

- name: Run with coverage
  run: |
    python -m pytest --cov=src/ --cov-report=html
```

### インテグレーションテスト
```yaml
- name: Run integration tests
  run: |
    docker-compose up -d
    sleep 10
    python -m pytest tests/integration/ -v
    docker-compose down
```

### テスト結果のレポート
```yaml
- name: Publish test results
  uses: EnricoMi/publish-unit-test-result-action@v2
  if: always()
  with:
    files: test-results/**/*.xml
```

## 7.6 コード品質チェック

### Lintingとフォーマッティング
```yaml
- name: Run linter
  run: |
    pip install flake8 black isort
    flake8 src/ tests/
    black --check src/ tests/
    isort --check-only src/ tests/
```

### セキュリティスキャン
```yaml
- name: Run security scan
  uses: github/super-linter@v5
  env:
    DEFAULT_BRANCH: main
    GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

## 7.7 依存関係管理

### Dependabotの設定
```yaml
# .github/dependabot.yml
version: 2
updates:
  - package-ecosystem: "pip"
    directory: "/"
    schedule:
      interval: "weekly"
    open-pull-requests-limit: 10
```

### 脆弱性アラートの自動修正
```yaml
- name: Update dependencies
  run: |
    pip install --upgrade pip
    pip install -r requirements.txt --upgrade
```

## 7.8 高度なワークフロー機能

### 条件分岐
```yaml
jobs:
  deploy:
    if: github.ref == 'refs/heads/main' && github.event_name == 'push'
    runs-on: ubuntu-latest
    steps:
      - name: Deploy
        run: echo "Deploying..."
```

### 環境変数とシークレット
```yaml
- name: Deploy with secrets
  run: |
    ssh -i ${{ secrets.SSH_KEY }} user@server
  env:
    API_KEY: ${{ secrets.API_KEY }}
```

### マトリックスビルド
```yaml
strategy:
  matrix:
    os: [ubuntu-latest, windows-latest, macos-latest]
    python-version: [3.8, 3.9, '3.10']
```

## 7.9 実践: CI/CDパイプライン構築

### 本プロジェクトでの実践
1. ワークフローディレクトリの作成
   ```bash
   mkdir -p .github/workflows
   ```

2. CIワークフローの作成
   ```yaml
   # .github/workflows/ci.yml
   name: CI
   on: [push, pull_request]
   jobs:
     test:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v4
         - name: Set up Python
           uses: actions/setup-python@v4
           with:
             python-version: '3.9'
         - name: Install dependencies
           run: pip install -r requirements.txt
         - name: Run tests
           run: python -m pytest tests/
   ```

3. ワークフローの実行確認
   - 変更をコミットしてプッシュ
   - Actionsタブで実行結果を確認

## 7.10 モニタリングと改善

### ワークフローの監視
- **実行履歴**: Actionsタブでの確認
- **成功率**: パイプラインの安定性
- **実行時間**: パフォーマンスの監視

### 改善ポイント
- **キャッシュの活用**: 依存関係のキャッシュ
- **並列実行**: ジョブの並列化
- **条件実行**: 不要な実行のスキップ

## 学習のポイント

- **段階的導入**: 基本的なCIから開始
- **テスト重視**: 自動テストを充実させる
- **フィードバック**: 迅速な結果通知
- **継続的改善**: ワークフローの最適化

## 次のステップ

CI/CDの自動化を理解したら、[セキュリティ機能とベストプラクティス](github-security-best-practices.md)に進みましょう。安全で効率的な運用を学びます。

---

**参考リンク**
- [GitHub Actions documentation](https://docs.github.com/en/actions)
- [Workflow syntax](https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions)