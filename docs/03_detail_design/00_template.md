# 詳細設計（テンプレ）

## 1. モジュール一覧と責務

|モジュール|役割|主な公開API|備考|
|---|---|---|---|
|`auto_mobile.settings`|設定読み込み|`load_settings()`|`.env` + `capabilities.json`|
|`auto_mobile.pages.*`|画面操作|各Pageのメソッド|Page Object|

## 2. 命名規約 / コーディング規約（最低限）

- **テスト**: `tests/test_*.py`
- **Page Object**: `src/auto_mobile/pages/<screen>.py`
- **関数/変数**: snake_case
- **クラス**: PascalCase

## 3. ディレクトリ設計（採用形）

```text
src/auto_mobile/
  settings.py
  pages/
  utils/
tests/
  conftest.py        # driver fixture（作る場合）
  test_*.py
```

## 4. driver fixture 設計（pytest）

### 4.1 fixture 名

- `driver`（例）

### 4.2 スコープ

- function / class / session のどれにするか:

### 4.3 後片付け

- `driver.quit()` を必ず呼ぶ
- 失敗時にスクショ採取（やる/やらない）

## 5. Page Object 設計

### 5.1 画面（Page）一覧

|画面|クラス名|責務|主なメソッド|
|---|---|---|---|
|ログイン|`LoginPage`|ID/PW入力、ログイン|`login()`|

### 5.2 locator 方針

- accessibility id / resource-id / xpath どれを基本にするか:
- locator の置き場（Page内/別ファイル）:

### 5.3 待機・操作の共通化

- 明示待機ユーティリティ（例: `wait_visible`）
- 例外時のログ

## 6. テストケース設計（詳細）

### 6.1 テストケース一覧

|ID|ファイル|目的|前提|期待結果|
|---|---|---|---|---|
|TC-001|`tests/test_login.py`|ログイン成功|ユーザー有効|ホーム表示|

### 6.2 データ設計

- ユーザー/パスワード/OTP などの扱い（`.env` 推奨）
- テストデータの初期化/後片付け

## 7. ログ・スクショ設計（詳細）

- 保存先:
- 命名規則:
- 取得タイミング:

## 8. 例外設計（詳細）

- リトライ条件:
- 失敗時に残す情報:

## 9. 変更履歴

- YYYY-MM-DD:
