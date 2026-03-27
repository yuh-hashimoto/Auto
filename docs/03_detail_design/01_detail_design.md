# 詳細設計

## 1. モジュール一覧と責務

| モジュール | 役割 | 主な公開 API | 備考 |
|---|---|---|---|
| `auto_mobile.driver_setup` | Appiumドライバー生成 | `create_driver()` | `.env` から設定読み込み |
| `auto_mobile.actions` | アクション関数・Excel I/O | `tap_step()`, `input_text_step()`, `verify_element_present()`, `reset_app()` | ロケーター管理・結果記録を含む |
| `auto_mobile.settings` | 設定ローダー | `load_settings()` | `AppiumSettings` dataclass を返す |
| `tests.main_uploadsign` | シナリオ: サインイン+アップロード | `run(driver)` | 単体実行可 |
| `tests.main_upload` | シナリオ: アップロードのみ | `run(driver)` | 単体実行可 |
| `MainRunner` | 全シナリオ一括実行 | エントリーポイント | シナリオを順番に実行 |

## 2. 命名規約 / コーディング規約

- **シナリオファイル**: `tests/main_<シナリオ名>.py`
- **関数/変数**: snake_case
- **クラス**: PascalCase
- **ロケーターキー**: `"PageName.ELEMENT_ID"` 形式（`actions.py` 内で `.` で分割）
- **ステップ関数**: `<操作>_step()` 形式（例: `tap_step`, `input_text_step`）
- **linter**: ruff（`pyproject.toml` で設定、行長100文字）

## 3. driver_setup.py 詳細

```python
create_driver(
    device_name: str | None = None,      # 省略時: env DEVICE_NAME
    app_package: str | None = None,      # 省略時: env APP_PACKAGE
    app_activity: str | None = None,     # 省略時: env APP_ACTIVITY
    appium_server_url: str | None = None, # 省略時: env APPIUM_REMOTE_URL
    no_reset: bool = True,               # アプリ状態を保持
) -> webdriver.Remote
```

- `UiAutomator2Options` を使用して Android 向けに設定
- `no_reset=True` でアプリのデータ・状態を保持したまま起動

## 4. actions.py 詳細

### 4.1 グローバル変数

| 変数 | 説明 | 設定元 |
|---|---|---|
| `LOCATOR_FILE` | LocatorList.xlsx のパス | 環境変数 `LOCATOR_FILE` |
| `RESULT_FILE` | テスト結果.xlsm のパス | 環境変数 `RESULT_FILE` |
| `RESULT_SHEET` | 結果シート名 | 固定値 `"テスト結果"` |
| `locator_cache` | ロケーターのメモリキャッシュ | `load_locators()` で初期化 |

### 4.2 ロケーター管理

**LocatorList.xlsx の列構成**

| 列 | 内容 | 例 |
|---|---|---|
| A: page | 画面名 | `HomePage` |
| B: locator_id | 要素ID | `MENU` |
| C: by | ロケーター種別 | `ID` / `ACCESSIBILITY_ID` / `ANDROID_UIAUTOMATOR` |
| D: value | ロケーター値 | `jp.co.sony.ips.portalapp:id/menu_button` |

**動的ロケーターの例**

```
value: //android.widget.TextView[@text="{name}"]
呼び出し: get_locator("LocalStoragePage.ITEM_BY_NAME", name="C0011")
展開後: //android.widget.TextView[@text="C0011"]
```

### 4.3 テスト結果記録

**テスト結果.xlsm の列構成**

| 列 | 内容 | 例 |
|---|---|---|
| A | タイムスタンプ | `2026-03-26 10:00:00` |
| B | シナリオ名 | `main_uploadsign.py` |
| C | ステップ名 | `HomePage.MENUをタップ` |
| D | ステップ種別 | `tap` / `input` / `verify` |
| E | ステータス | `SUCCESS` / `FAIL` |
| F | 失敗理由 | 例外メッセージ |

- シナリオ名は `inspect.stack()` でコールスタックを遡り `main_` で始まるファイル名を取得
- `win32com` 経由で Excel を操作することでマクロ・ボタンを保持したまま書き込む

### 4.4 step() ラッパーの動作フロー

```
step(driver, step_name, func, step_type)
    │
    ├── func() 実行
    │   ├── 成功 → print "✅ SUCCESS" → write_result(..., "SUCCESS")
    │   └── 例外 → print "❌ FAIL" → write_result(..., "FAIL", str(e))
    └── bool を返す（True=成功, False=失敗）
```

### 4.5 tap_step() のスクロール探索フロー

```
tap_step(driver, locator_key, max_scroll=10, timeout=20)
    │
    ├── get_locator() でロケーター取得
    └── ループ（最大 max_scroll 回）
        ├── WebDriverWait で要素待機 → クリック → return
        └── TimeoutException → UiScrollable.scrollForward() → 次のループ
            └── NoSuchElementException（スクロール不可）→ break → 例外送出
```

## 5. シナリオ設計

### 5.1 シナリオ一覧

| ファイル | シナリオ名 | 前提 | 概要 |
|---|---|---|---|
| `tests/main_uploadsign.py` | サインイン+アップロード | アプリ起動済み | サインイン → ファイルアップロード |
| `tests/main_upload.py` | アップロードのみ | サインイン済み | ファイル選択 → アップロード → 完了確認 |

### 5.2 main_uploadsign のステップ詳細

| # | ロケーターキー | 操作 | 備考 |
|---|---|---|---|
| 1 | - | `reset_app()` | アプリ再起動 |
| 2 | `HomePage.MENU` | tap | メニューを開く |
| 3 | `MenuPage.SIGNIN` | tap | サインイン画面へ |
| 4 | `SigninPage.EMAIL_FIELD` | tap + input | メールアドレス入力 |
| 5 | `SigninPage.NEXT` | tap | 次へ |
| 6 | `SigninPage.PASSWORD_FIELD` | tap + input | パスワード入力 |
| 7 | `SigninPage.CLOUD_SIGNIN` | tap | クラウドサインイン実行 |
| 8 | `SignInSuccessPage.NEXT` | tap_long | 完了（長め待機） |
| 9 | `MenuPage.BACK` | tap_long | ホームへ戻る |
| 10 | `HomePage.SEE_ALL1` | tap | ファイル一覧へ |
| 11 | `LocalStoragePage.ITEM_BY_NAME` | tap | ファイル選択（name指定） |
| 12 | `OnePlayPage.UPLOAD` | tap | アップロード開始 |
| 13 | `SelectUploadDestinationPage.FOLDER` | tap | フォルダ選択（name指定） |
| 14 | `SelectUploadDestinationPage.OK` | tap | 確定 |

### 5.3 main_upload のステップ詳細

| # | ロケーターキー | 操作 | 備考 |
|---|---|---|---|
| 1 | - | `reset_app()` | アプリ再起動 |
| 2 | `HomePage.SEE_ALL1` | tap | ファイル一覧へ |
| 3 | `LocalStoragePage.ITEM_BY_NAME` | tap | ファイル選択（name指定） |
| 4 | `OnePlayPage.UPLOAD` | tap | アップロード開始 |
| 5 | `SelectUploadDestinationPage.FOLDER` | tap | フォルダ選択（name指定） |
| 6 | `SelectUploadDestinationPage.OK` | tap | 確定 |
| 7 | `UploadProgressPage.UPLOADED_ITEM` | verify | アイテム名の表示確認 |
| 8 | `UploadProgressPage.SUCCESS_ICON` | verify | 成功アイコンの表示確認 |

## 6. 新規シナリオの追加手順

1. `templates/モジュールテンプレ.py` を `tests/main_<名前>.py` にコピー
2. `run(driver)` 内に `actions.*_step()` を使って操作手順を記述
3. 必要なロケーターを `data/LocatorList.xlsx` に追加
4. `MainRunner.py` に `import` して `run(driver)` の呼び出しを追加

## 7. 例外設計

| 例外クラス | 発生箇所 | 対処 |
|---|---|---|
| `TimeoutException` | `tap_step` の要素待機 | スクロールして再試行、上限到達で `TimeoutError` 送出 |
| `NoSuchElementException` | スクロール操作 | スクロール不可と判断してループを抜ける |
| `FileNotFoundError` | Excel ファイル読み込み | 即時例外送出（ファイル配置を確認） |
| `KeyError` | ロケーター未定義 | 即時例外送出（LocatorList.xlsx を確認） |
| その他の例外 | 各ステップ | `step()` でキャッチし FAIL として記録、後続ステップを継続 |

## 8. 変更履歴

| 日付 | 内容 |
|---|---|
| 2026-03-26 | 初版作成（LocationExcel化 からの移植に伴い設計を文書化） |
