# 2. リポジトリの作成と初期設定

新規リポジトリの作成から初期設定までを学びます。この章では、プロジェクトのスタートアップに必要な基本的な設定をカバーします。

## 2.1 新規リポジトリの作成

### リポジトリ作成の手順
1. GitHub.comにログイン
2. 右上の「+」アイコン > 「New repository」をクリック
3. リポジトリ名を入力（例: `my-awesome-project`）
4. 説明を入力（オプション）
5. Public/Privateを選択
6. 「Add a README file」にチェック（推奨）
7. 「Add .gitignore」にチェック（推奨）
8. ライセンスを選択（オプション）
9. 「Create repository」をクリック

### リポジトリ名の命名規則
- 小文字を使用
- ハイフンまたはアンダースコアで単語を区切る
- プロジェクトの内容がわかる名前
- 例: `auto-mobile-testing`, `web-scraper-tool`

## 2.2 READMEファイルの設定

### READMEの重要性
- プロジェクトの顔となるファイル
- 初めて訪れた人にプロジェクトを説明
- インストール方法、使用方法を記載

### READMEの構成要素
```markdown
# プロジェクト名

プロジェクトの簡単な説明

## 特徴

- 特徴1
- 特徴2
- 特徴3

## インストール

```bash
インストールコマンド
```

## 使用方法

基本的な使い方の説明

## 貢献

貢献方法の説明

## ライセンス

ライセンス情報
```

### 本プロジェクトのREADME
本プロジェクトの`README.md`を確認してみましょう：
- プロジェクトの目的
- インストール手順
- 使用方法
- プロジェクト構造

## 2.3 .gitignoreファイルの設定

### .gitignoreとは
- Git管理から除外するファイルを指定
- 機密情報、一時ファイル、ビルド成果物を除外

### Pythonプロジェクトの.gitignore例
```
# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class

# C extensions
*.so

# Distribution / packaging
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# PyInstaller
*.manifest
*.spec

# Installer logs
pip-log.txt
pip-delete-this-directory.txt

# Unit test / coverage reports
htmlcov/
.tox/
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
.hypothesis/
.pytest_cache/

# Virtual environments
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
```

## 2.4 ライセンスの選択

### ライセンスの種類
- **MIT License**:  permissive（寛容）ライセンス
- **Apache 2.0**: 特許条項を含むライセンス
- **GPL**: copyleftライセンス
- **BSD**: permissiveライセンス

### 選択のポイント
- プロジェクトの性質による
- オープンソースにするか
- 商用利用を許可するか

## 2.5 コラボレーターの招待

### コラボレーターの追加
1. リポジトリのSettingsタブを開く
2. 左メニューから「Collaborators」を選択
3. 「Add people」をクリック
4. 招待したいユーザーのGitHubユーザー名を入力
5. 権限レベルを選択（Read/Write/Admin）

### 権限レベル
- **Read**: 読み取り専用
- **Write**: 読み書き可能
- **Admin**: 管理者権限

### 組織での運用
- Organizationを作成
- Teamで権限管理
- より細かいアクセス制御

## 2.6 プロジェクトの初期構造化

### フォルダ構成の考え方
```
project-root/
├── src/           # ソースコード
├── tests/         # テストコード
├── docs/          # ドキュメント
├── config/        # 設定ファイル
├── scripts/       # スクリプト
├── data/          # データファイル
├── templates/     # テンプレート
├── .github/       # GitHub設定
├── README.md      # プロジェクト説明
├── LICENSE        # ライセンス
└── .gitignore     # 除外ファイル
```

### 本プロジェクトの構造
本プロジェクトの構造を確認：
- `src/auto_mobile/`: メインソースコード
- `tests/`: テストコード
- `docs/`: ドキュメント
- `config/`: 設定ファイル
- `templates/`: テンプレート

## 2.7 初期コミットの作成

### 最初のコミット
```bash
# 初期ファイルの作成後
git add .
git commit -m "Initial commit: Set up project structure"
git push -u origin main
```

### コミットメッセージのガイドライン
- 英語で書く
- 現在形で書く
- 簡潔にまとめる
- 例: "Add user authentication feature"

## 2.8 実践: リポジトリ設定の確認

### 本プロジェクトでの確認
1. リポジトリのSettingsを確認
2. Branches設定を確認
3. Collaboratorsを確認
4. .gitignoreの内容を確認

## 学習のポイント

- **READMEは重要**: プロジェクトの第一印象
- **適切な.gitignore**: 不要なファイルをコミットしない
- **ライセンスの選択**: プロジェクトの利用条件を明確に
- **構造化されたフォルダ**: 保守性の高いプロジェクト

## 次のステップ

リポジトリの基本設定が完了したら、[ブランチング戦略とワークフロー](github-branching-workflow.md)に進みましょう。効率的な開発フローを学びます。

---

**参考リンク**
- [Creating a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository)
- [About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)