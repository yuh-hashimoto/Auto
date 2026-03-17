# 基本設計（テンプレ）

## 1. 目的 / 設計方針

- **目的**:（例: スモークの自動化、回帰の短縮）
- **設計方針**:
  - Page Object を採用する/しない
  - テストと共通処理を分離する
  - 設定は `.env` と `config/capabilities.json` に寄せる

## 2. 全体アーキテクチャ概要

### 2.1 構成要素

- テスト実行: `pytest`
- 自動化クライアント: `Appium-Python-Client`
- WebDriver: `selenium`
- 設定: `.env` / `config/capabilities.json`

### 2.2 フォルダ構成（採用形）

```text
src/auto_mobile/         # 共通処理（あなたのコード）
tests/                   # テストコード
config/                  # capabilities（例/手元）
docs/                    # ドキュメント
```

## 3. 実行方式（ローカル / CI）

- **ローカル**:
  - 例: `pytest -q`
- **CI**:（将来やる場合）
  - 実行タイミング:
  - 実行環境:
  - 成果物（ログ/レポート）:

## 4. 設定設計

### 4.1 `.env`

- **管理対象**: Appium URL、認証情報、環境切替キーなど
- **Git管理**: しない（`.env.example` のみ管理）

### 4.2 `config/capabilities.json`

- **管理対象**: platformName、automationName、deviceName、appPackage/appActivity、noReset など
- **Git管理**: しない（`capabilities.example.json` のみ管理）

## 5. driver 生成設計（責務）

- **入力**: remote_url / capabilities
- **出力**: WebDriver インスタンス
- **生成場所**:
  - 例: `src/auto_mobile/driver_factory.py`
- **ライフサイクル**:
  - テスト単位（function）/ クラス単位（class）/ セッション単位（session）

## 6. テスト設計（基本方針）

- **粒度**: スモーク / 回帰 / 機能別
- **テストデータ**: 固定 / 生成 / 外部投入
- **待機**: implicit wait は最小、explicit wait を基本、など

## 7. 例外・リトライ・安定化方針

- Flaky 対応方針:
- 失敗時の情報収集（スクショ/ログ）:

## 8. ログ/レポート設計（最低限）

- どこに何を出すか:
  - pytest の標準出力
  - 失敗時スクショ（保存先）
  - Appium server log（必要なら）

## 9. セキュリティ / 秘密情報の扱い

- `.env` に置くもの:
- Git に入れないもの:

## 10. 未決事項

- [ ] 
