# 手作業セットアップ手順（このひな形を自分で作る）

このドキュメントは、`C:\git\Auto` を起点に **Appium + Python** の自動化プロジェクトひな形を、**手作業で同じ状態に再現**するための手順書です。  
（このリポジトリでは `scripts/bootstrap.ps1` で自動化していますが、その中身を手順化したものです）

## まず結論：この構成で「できるようになること」

- **プロジェクトとしての土台ができる**: フォルダの役割が決まり、どこに何を置くか迷いにくくなります。
- **依存関係を一括管理できる**: 必要なライブラリ（Appium/Selenium/pytest など）を `pyproject.toml` で管理できます。
- **環境差分を安全に分離できる**: `.env` や `capabilities.json`（端末・環境依存）を Git 管理から外し、機密/差分を漏らしにくくできます。
- **テストを実行できる状態になる**: `pytest` でテストを動かせます（最小のスモークテスト付き）。
- **Git で変更履歴を残せる**: どのファイルをいつどう変えたか追跡でき、チーム開発の前提が整います。

## このひな形で作ったもの（ファイルの目的まとめ）

- **`.gitignore`**: Git に入れないファイルを指定します（仮想環境 `.venv`、キャッシュ、`.env` など）。
- **`pyproject.toml`**: Python プロジェクトの設定・依存関係の宣言（何をインストールするか）をまとめます。
- **`src/auto_mobile/`**: あなたの実装（driver生成、共通処理、Page Object など）を置く場所です。
  - **`src/auto_mobile/settings.py`**: `.env` と `capabilities.json` を読み込み、実行時設定を 1 箇所に集約する雛形です。
- **`tests/`**: テストコード置き場です（`pytest` がここを探します）。
- **`config/capabilities.example.json`**: capabilities のサンプルです（実環境用は `capabilities.json` を作って編集）。
- **`.env.example`**: 環境変数のサンプルです（実環境用は `.env` を作って編集）。
- **`.vscode/`**: VSCode/Cursor での開発体験を揃えるための設定です（推奨拡張、仮想環境の参照など）。
- **`scripts/bootstrap.ps1`**: 依存導入や設定ファイル作成を自動化するスクリプトです（手作業でも可）。
- **`README.md`**: プロジェクトの使い方（入口）を書きます。
- **`LICENSE`**: 利用条件（MIT）を明示します（社内で不要なら削除/変更してOKです）。

## 1. 作業フォルダを用意

目的: 「このフォルダがプロジェクトのルート（起点）」になります。

```powershell
mkdir C:\git\Auto
cd C:\git\Auto
```

## 2. フォルダ構成を作成

目的: 置き場を最初に決めると、後から整理しやすくなります。

```powershell
mkdir src, tests, config, scripts, .vscode
mkdir src\auto_mobile
```

## 3. Git を初期化

目的: 変更履歴を残せる状態にします（この時点ではまだコミットはありません）。

```powershell
git init
```

## 4. `.gitignore` を作成

目的: **Git に入れるべきでないもの**（個人環境のゴミ、キャッシュ、機密）を、誤ってコミットしないためです。

ルートに `.gitignore` を作り、以下を貼り付けます（必要に応じて追加/削除OK）。

```gitignore
.venv/
__pycache__/
*.py[cod]
*.pyd
.pytest_cache/
.ruff_cache/
.mypy_cache/
.coverage
htmlcov/
.tox/

# Appium / mobile artifacts
*.log
reports/
allure-results/
allure-report/
screenshots/
videos/

# Environment / secrets
.env
.env.*
!.env.example

# IDE
.vscode/*
!.vscode/settings.json
!.vscode/extensions.json

# OS
Thumbs.db
Desktop.ini
```

## 5. `pyproject.toml` を作成（依存管理）

目的: 「このプロジェクトは何が必要か」を機械的に再現できるようにします。  
ここに書いた内容を元に `pip install -e ".[dev]"` が動き、必要ライブラリが入ります。

ルートに `pyproject.toml` を作り、以下を貼り付けます。

```toml
[build-system]
requires = ["setuptools>=68", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "auto-mobile"
version = "0.1.0"
description = "Appium + Python mobile automation template"
readme = "README.md"
requires-python = ">=3.10"
license = { text = "MIT" }
authors = [{ name = "Your Name" }]
dependencies = [
  "Appium-Python-Client>=4.0.0",
  "selenium>=4.18.0",
  "python-dotenv>=1.0.0",
]

[project.optional-dependencies]
dev = [
  "pytest>=8.0.0",
  "ruff>=0.6.0",
]

[tool.setuptools]
package-dir = {"" = "src"}

[tool.setuptools.packages.find]
where = ["src"]

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-ra"

[tool.ruff]
line-length = 100
target-version = "py310"

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP"]
```

## 6. Python パッケージの最小ファイルを作成

目的: `src/` 配下を「Pythonのパッケージ」として扱えるようにします。  
`pip install -e .`（編集可能インストール）により、`src/auto_mobile` のコードを即座に import できるようになります。

### `src/auto_mobile/__init__.py`

```python
__all__ = []
```

### `src/auto_mobile/settings.py`（設定読み込み雛形）

目的: 実行時に必要な値（Appium の接続先URL、capabilities）を **1箇所に集約**します。  
`.env` と `config/capabilities.json` を読み、未設定ならエラーで気づけるようにしています。

```python
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from dotenv import load_dotenv


@dataclass(frozen=True)
class AppiumSettings:
    remote_url: str
    capabilities: dict[str, Any]


def load_settings(
    *,
    env_file: Path | None = None,
    capabilities_path: Path = Path("config/capabilities.json"),
) -> AppiumSettings:
    if env_file is None:
        load_dotenv()
    else:
        load_dotenv(env_file)

    remote_url = _getenv_required("APPIUM_REMOTE_URL")
    capabilities = _load_capabilities(capabilities_path)
    return AppiumSettings(remote_url=remote_url, capabilities=capabilities)


def _load_capabilities(path: Path) -> dict[str, Any]:
    import json

    if not path.exists():
        example = Path(str(path) + ".example")
        raise FileNotFoundError(
            f"{path} が見つかりません。{example} をコピーして作成してください。"
        )

    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError(f"{path} の中身は JSON オブジェクト(dict)にしてください。")
    return data


def _getenv_required(name: str) -> str:
    import os

    value = os.getenv(name)
    if value is None or value.strip() == "":
        raise RuntimeError(f"環境変数 {name} が未設定です。(.env を作成してください)")
    return value
```

## 7. 設定ファイルの「例」を作成

目的: 実環境ファイル（`.env` や `capabilities.json`）は人や端末で変わるため、**テンプレ**を置きます。

### `.env.example`

```dotenv
# Appium server URL (例: http://127.0.0.1:4723)
APPIUM_REMOTE_URL=http://127.0.0.1:4723
```

### `config/capabilities.example.json`

```json
{
  "platformName": "Android",
  "appium:automationName": "UiAutomator2",
  "appium:deviceName": "Android Emulator",
  "appium:appPackage": "com.example",
  "appium:appActivity": ".MainActivity",
  "appium:noReset": true
}
```

### `config/capabilities.json` と `.env` を作成（例からコピー）

目的: 自分の環境用ファイルを作ります（Git 管理しない前提）。

```powershell
Copy-Item .env.example .env
Copy-Item .\config\capabilities.example.json .\config\capabilities.json
```

> `.env` と `config/capabilities.json` は **環境依存**なので、Git 管理しない運用が一般的です（このひな形もそうしています）。

## 8. 最小テストを作成（動作確認用）

目的: 最初に「テストが動く」ことを確認するためのダミーテストです。  
ここが通る＝仮想環境・依存導入・pytest の動線が一通りOKという意味になります。

### `tests/test_smoke.py`

```python
def test_smoke():
    assert True
```

## 9. VSCode 設定（任意）

目的: エディタが `.venv` を使うように揃えたり、pytest/ruff を使いやすくします（チームで共有しやすい）。

### `.vscode/settings.json`

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}\\.venv\\Scripts\\python.exe",
  "python.testing.pytestEnabled": true,
  "python.testing.pytestArgs": ["-q"],
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.fixAll": "explicit",
    "source.organizeImports": "explicit"
  },
  "ruff.enable": true
}
```

### `.vscode/extensions.json`

```json
{
  "recommendations": [
    "ms-python.python",
    "charliermarsh.ruff",
    "ms-python.vscode-pylance"
  ]
}
```

## 10. Python 仮想環境を作成して依存を導入

目的: プロジェクト専用の環境（仮想環境）に依存を閉じ込め、PC全体を汚さずに開発します。

Python の起動コマンドは環境によって `py` / `python` どちらかになります。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -U pip
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
```

## 11. テスト実行（最終確認）

目的: ひな形が「実行できる状態」になったことを確認します。

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

`1 passed` になれば OK です。

## 12. Git の最初のコミット（任意）

目的: ここまでの“土台”を履歴として確定します。以降は変更が追えるようになります。

```powershell
git add .
git commit -m "chore: initialize appium python project template"
```

## 参考：このリポジトリにある自動化スクリプト

- `scripts/bootstrap.ps1`: 上記のうち「仮想環境作成〜依存導入〜`.env` と `capabilities.json` の生成」をまとめて実行します。
