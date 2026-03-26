# 基本設計

## 1. 目的 / 設計方針

- **目的**: Sony IPS Portal App の UI 操作（サインイン・ファイルアップロード）を自動化し、テスト結果を Excel に記録する
- **設計方針**:
  - ロケーターは Excel（`LocatorList.xlsx`）で一元管理し、コード変更なしに更新できる
  - アクション関数（タップ・入力・確認）は `actions.py` に集約して再利用する
  - シナリオ（`main_*.py`）はアクション関数を呼び出すだけのシンプルな構成にする
  - 環境依存の値（URL・デバイス情報・ファイルパス）は `.env` に寄せ、Git 管理しない
  - テスト結果は `テスト結果.xlsm`（マクロ入り）に自動書き込みし、色分けで視認性を確保する

## 2. 全体アーキテクチャ概要

### 2.1 構成要素

```
[MainRunner.py]
    │
    ├── [tests/main_uploadsign.py]  ← シナリオ（サインイン+アップロード）
    └── [tests/main_upload.py]      ← シナリオ（アップロードのみ）
            │
            ├── [src/auto_mobile/actions.py]      ← アクション関数 + Excel I/O
            │       ├── LocatorList.xlsx           ← ロケーター定義
            │       └── テスト結果.xlsm            ← テスト結果記録
            └── [src/auto_mobile/driver_setup.py] ← Appiumドライバー生成
                        │
                    [.env]                         ← 環境設定
```

### 2.2 フォルダ構成

```
Auto/
├── src/auto_mobile/
│   ├── driver_setup.py   # Appiumドライバー生成
│   ├── actions.py        # アクション関数・Excel管理
│   └── settings.py       # 設定ローダー（dotenv）
├── tests/
│   ├── main_uploadsign.py  # シナリオ: サインイン+アップロード
│   └── main_upload.py      # シナリオ: アップロードのみ
├── templates/
│   └── モジュールテンプレ.py  # 新規シナリオ作成用
├── data/                   # Excelファイル置き場（Git管理外）
├── config/
│   └── capabilities.example.json
├── MainRunner.py           # 全シナリオ一括実行
└── .env                    # 環境設定（Git管理外）
```

## 3. 実行方式

- **ローカル（一括実行）**: `python MainRunner.py`
- **ローカル（単体実行）**: `python tests/main_uploadsign.py` など
- **CI**: 現時点では未対応（`win32com` が Windows 専用のため要検討）

## 4. 設定設計

### 4.1 `.env`

| 変数名 | 説明 | デフォルト値 |
|---|---|---|
| `APPIUM_REMOTE_URL` | AppiumサーバーURL | `http://localhost:4723` |
| `DEVICE_NAME` | 接続デバイス名 | `QV77021SER` |
| `APP_PACKAGE` | アプリパッケージ名 | `jp.co.sony.ips.portalapp` |
| `APP_ACTIVITY` | 起動アクティビティ | `.MainActivity` |
| `LOCATOR_FILE` | LocatorList.xlsx のパス | `data\LocatorList.xlsx` |
| `RESULT_FILE` | テスト結果.xlsm のパス | `data\テスト結果.xlsm` |

- Git 管理: しない（`.env.example` のみ管理）

### 4.2 `config/capabilities.json`

- デバイス・アプリ情報の雛形（`capabilities.example.json` のみ Git 管理）
- `driver_setup.py` では `.env` の値を優先し、`capabilities.json` は補助的に使用

## 5. ドライバー生成設計

- **モジュール**: `src/auto_mobile/driver_setup.py`
- **関数**: `create_driver(device_name, app_package, app_activity, appium_server_url, no_reset)`
- **動作**: 引数省略時は `.env` の環境変数から読み込む
- **ライフサイクル**: シナリオ単位で生成・破棄（`try/finally` で `driver.quit()` を保証）
- **自動化エンジン**: UiAutomator2（Android）

## 6. ロケーター管理設計

- **管理場所**: `data/LocatorList.xlsx`
- **列構成**: `page`（画面名）、`locator_id`（要素ID）、`by`（ロケーター種別）、`value`（ロケーター値）
- **ロケーター種別**: `ID`、`ACCESSIBILITY_ID`、`ANDROID_UIAUTOMATOR`
- **キャッシュ**: 初回読み込み後はメモリにキャッシュし、Excel の重複読み込みを防ぐ
- **動的ロケーター**: `value` に `{name}` などのプレースホルダーを使用し、実行時に `format()` で展開

## 7. アクション設計

すべてのアクションは `step()` ラッパーを通じて実行され、結果を自動記録する。

| 関数 | 操作 | 特徴 |
|---|---|---|
| `tap_step()` | タップ | スクロール対応（最大10回）、タイムアウト20秒 |
| `tap_step_long()` | タップ（長め待機） | スクロール対応、タイムアウト30秒 |
| `long_tap_step()` | 長押し | `longClickGesture` 使用 |
| `input_text_step()` | テキスト入力 | `mobile: type` で日本語対応 |
| `verify_element_present()` | 要素表示確認 | タイムアウト30秒 |
| `reset_app()` | アプリリセット | `terminate_app` → `activate_app` |

## 8. テスト結果記録設計

- **記録先**: `data/テスト結果.xlsm`（マクロ・ボタン保持のため `win32com` 経由で操作）
- **記録タイミング**: 各ステップの SUCCESS / FAIL 時に即時書き込み
- **記録内容**: タイムスタンプ、シナリオ名、ステップ名、ステップ種別、ステータス、失敗理由
- **色分け**: SUCCESS=緑、FAIL=赤、その他=黄

## 9. 例外・安定化方針

- 各ステップは `try/except` で囲み、例外発生時も後続ステップを継続実行する
- スクロール付き要素探索により、画面外の要素にも対応する
- `time.sleep(2)` を各ステップ前に挿入し、画面遷移の安定を待つ
- `driver.quit()` は `finally` ブロックで必ず実行し、セッションリークを防ぐ

## 10. セキュリティ / 秘密情報の扱い

- `.env` に置くもの: Appium URL、デバイス名、アプリ情報、Excel パス
- Git に入れないもの: `.env`、`data/*.xlsx`、`data/*.xlsm`、認証情報
- 認証情報（メール・パスワード）は現状シナリオ内に記述されているが、`.env` への移行を推奨

## 11. 未決事項

- [ ] 認証情報の `.env` 管理への完全移行
- [ ] 失敗時のスクリーンショット自動取得
- [ ] CI/CD 環境（Linux）での実行方法（`win32com` 代替の検討）
