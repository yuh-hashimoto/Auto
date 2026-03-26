# Auto Mobile (Appium + Python)

Sony IPS Portal App を対象とした Android 自動化テストプロジェクトです。
Appium + Python + Excel ベースのロケーター管理でシナリオを実行します。

## フォルダ構成

```
Auto/
├── src/auto_mobile/          # コアライブラリ
│   ├── driver_setup.py       # Appiumドライバー初期化
│   ├── actions.py            # アクション関数 + Excelロケーター管理
│   └── settings.py           # 設定ローダー
├── tests/                    # シナリオスクリプト
│   ├── main_uploadsign.py    # サインイン + アップロード
│   └── main_upload.py        # アップロードのみ
├── templates/
│   └── モジュールテンプレ.py  # 新規シナリオ作成用テンプレート
├── data/                     # Excelファイル置き場（Git管理外）
│   ├── LocatorList.xlsx      # ロケーター定義（要配置）
│   └── テスト結果.xlsm       # テスト結果記録（要配置）
├── config/
│   └── capabilities.example.json
├── MainRunner.py             # 全シナリオ一括実行
├── .env.example              # 環境変数テンプレート
└── pyproject.toml
```

## セットアップ

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .[dev]
```

## 設定

`.env.example` をコピーして `.env` を作成し、環境に合わせて編集してください。

```powershell
Copy-Item .env.example .env
```

主な設定項目:

| 変数 | 説明 |
|------|------|
| `APPIUM_REMOTE_URL` | AppiumサーバーのURL |
| `DEVICE_NAME` | 接続するAndroidデバイス名 |
| `APP_PACKAGE` | 対象アプリのパッケージ名 |
| `APP_ACTIVITY` | 起動アクティビティ名 |
| `LOCATOR_FILE` | LocatorList.xlsx のパス |
| `RESULT_FILE` | テスト結果.xlsm のパス |

## Excelファイルの配置

`data/` フォルダに以下を配置してください（Git管理外）:

- `LocatorList.xlsx` : ロケーター定義（列: page, locator_id, by, value）
- `テスト結果.xlsm` : テスト結果記録用（マクロ入り）

## 実行

```powershell
# 全シナリオ実行
python MainRunner.py

# 個別シナリオ実行
python tests/main_uploadsign.py
python tests/main_upload.py
```

## 新しいシナリオの追加

1. `templates/モジュールテンプレ.py` を `tests/main_<名前>.py` にコピー
2. `run()` 内に操作手順を記述
3. `MainRunner.py` に import して呼び出しを追加

## 前提条件

- Windows 10/11
- Python 3.10+
- Appium Server 2.x（`localhost:4723`）
- Android デバイスまたはエミュレーター
- Sony IPS Portal App インストール済み
- Microsoft Excel（テスト結果書き込みに使用）
