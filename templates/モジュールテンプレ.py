"""
モジュールテンプレ.py - 新規シナリオ作成用テンプレート

使い方:
  1. このファイルを tests/ にコピーして main_<シナリオ名>.py にリネーム
  2. run() 内に操作手順を記述する
  3. MainRunner.py に import して呼び出す
"""

from auto_mobile import actions, driver_setup


# =========================
# シナリオ本体（Runnerから呼ばれる）
# =========================
def run(driver):
    """
    新しいシナリオをここに書く
    driver : Appium driver
    """
    actions.reset_app(driver)

    # =========================
    # 操作手順（ここを修正する）
    # =========================

    # 例: actions.tap_step(driver, "PageName.ELEMENT_ID")
    # 例: actions.input_text_step(driver, "PageName.FIELD", "入力テキスト")
    # 例: actions.verify_element_present(driver, "PageName.ELEMENT_ID")


# =========================
# 単体実行モード
# =========================
if __name__ == "__main__":
    driver = driver_setup.create_driver()
    try:
        run(driver)
    finally:
        driver.quit()
